import face_recognition
import os
import numpy as np
from sklearn.model_selection import StratifiedKFold
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report
import matplotlib.pyplot as plt
from sklearn.svm import SVC
import pickle
from tqdm import tqdm
import cv2
import albumentations as A
from collections import defaultdict

class FacePreprocessor:
    def __init__(self, min_face_size=(30, 30), blur_background=True):
        self.min_face_size = min_face_size
        self.blur_background = blur_background
        self.augmenter = A.Compose([
            A.RandomBrightnessContrast(brightness_limit=0.2, contrast_limit=0.2, p=0.5),
            A.GaussNoise(var_limit=(10.0, 50.0), p=0.3),
            A.OneOf([
                A.MotionBlur(blur_limit=(3, 7)),  # Specify a range or fixed value
                A.MedianBlur(blur_limit=(3, 7)),  # Specify a range or fixed value
                A.GaussianBlur(blur_limit=(3, 7)),  # Specify a range or fixed value
            ], p=0.3),
            A.ImageCompression(quality_lower=85, quality_upper=100, p=0.3),
            A.RandomGamma(gamma_limit=(80, 120), p=0.3),
        ])


    def blur_background_around_face(self, image, face_location):
        """Blur the background while keeping the face region clear"""
        top, right, bottom, left = face_location

        # Create a copy of the image with strong blur
        blurred = cv2.GaussianBlur(image, (99, 99), 30)

        # Create a mask for the face region
        mask = np.zeros(image.shape[:2], dtype=np.uint8)
        # Add padding around face
        padding = int(min(bottom - top, right - left) * 0.3)
        cv2.rectangle(mask,
            (max(0, left - padding), max(0, top - padding)),
            (min(image.shape[1], right + padding), min(image.shape[0], bottom + padding)),
            255, -1)

        # Blend the original and blurred images
        mask_3d = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR) / 255.0
        result = image * mask_3d + blurred * (1 - mask_3d)
        return result.astype(np.uint8)

    def process_image(self, image_path, augment=False):
        """Process a single image with face detection and optional augmentation"""
        # Read image
        image = cv2.imread(image_path)
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        # Find faces with different detection parameters
        face_locations = face_recognition.face_locations(
            image,
            model="cnn"  # Use CNN model for better accuracy
        )

        if not face_locations:
            # Try again with different parameters
            image_small = cv2.resize(image, (0, 0), fx=0.5, fy=0.5)
            face_locations_small = face_recognition.face_locations(
                image_small,
                model="hog"  # Fall back to HOG for speed
            )
            if face_locations_small:
                face_locations = [(top*2, right*2, bottom*2, left*2)
                                for top, right, bottom, left in face_locations_small]

        results = []
        for face_location in face_locations:
            top, right, bottom, left = face_location
            face_width = right - left
            face_height = bottom - top

            # Skip if face is too small
            if face_width < self.min_face_size[0] or face_height < self.min_face_size[1]:
                continue

            # Create working copy of image
            processed_image = image.copy()

            # Blur background if enabled
            if self.blur_background:
                processed_image = self.blur_background_around_face(processed_image, face_location)

            # Apply augmentation if requested
            if augment:
                # Convert to PIL Image for augmentation
                augmented = self.augmenter(image=processed_image)
                processed_image = augmented['image']

            # Get face encoding
            face_encoding = face_recognition.face_encodings(processed_image, [face_location])[0]
            results.append((processed_image, face_encoding, face_location))

        return results
    
class FaceRecognitionPredictor:
    def __init__(self, model_path):
        """Initialize predictor with a saved model"""
        with open(model_path, 'rb') as f:
            model_data = pickle.load(f)
            self.classifier = model_data['classifier']
            self.label_encoder = model_data['label_encoder']
            self.training_history = model_data.get('training_history', None)

        self.preprocessor = FacePreprocessor(min_face_size=(30, 30), blur_background=True)

    def predict_single_image(self, image_path, threshold=0.5):
        """Predict identity from a single image"""
        results = self.preprocessor.process_image(image_path)
    
        if not results:
            return "No faces detected", 0.0
    
        # Use the largest face for prediction
        largest_face = max(results, key=lambda x:
            (x[2][2]-x[2][0]) * (x[2][1]-x[2][3]))
    
        probabilities = self.classifier.predict_proba([largest_face[1]])[0]
        prediction_encoded = np.argmax(probabilities)
        prediction = self.label_encoder.inverse_transform([prediction_encoded])[0]
        confidence = np.max(probabilities)
    
        if confidence < threshold:
            return "Not Found", confidence
    
        return prediction, confidence


    def predict_batch(self, image_paths):
        """Predict identities for multiple images"""
        results = []
        for image_path in tqdm(image_paths):
            try:
                prediction, confidence = self.predict_single_image(image_path)
                results.append({
                    'image_path': image_path,
                    'prediction': prediction,
                    'confidence': confidence
                })
            except Exception as e:
                print(f"Error processing {image_path}: {str(e)}")
                results.append({
                    'image_path': image_path,
                    'prediction': 'Error',
                    'confidence': 0.0,
                    'error': str(e)
                })

        return results

    def get_known_identities(self):
        """Return list of all known identities"""
        return list(self.label_encoder.classes_)

    def show_training_history(self):
        """Display training history if available"""
        if self.training_history is None:
            print("No training history available in the saved model")
            return

        plt.figure(figsize=(12, 4))

        # Plot accuracy
        plt.subplot(1, 2, 1)
        plt.plot(self.training_history['train_accuracy'], label='Train Accuracy')
        plt.plot(self.training_history['val_accuracy'], label='Validation Accuracy')
        plt.title('Model Accuracy over Epochs')
        plt.xlabel('Epoch')
        plt.ylabel('Accuracy')
        plt.legend()

        # Plot loss
        plt.subplot(1, 2, 2)
        plt.plot(self.training_history['train_loss'], label='Train Loss')
        plt.plot(self.training_history['val_loss'], label='Validation Loss')
        plt.title('Model Loss over Epochs')
        plt.xlabel('Epoch')
        plt.ylabel('Loss')
        plt.legend()

        plt.tight_layout()


        plt.show()

def load_balanced_dataset(dataset_path, preprocessor, augmentation_count=2):
    """
    Load dataset while keeping track of data per person
    Returns data organized by person for stratified splitting
    """
    data_by_person = defaultdict(list)

    for person_name in tqdm(os.listdir(dataset_path)):
        person_dir = os.path.join(dataset_path, person_name)

        if not os.path.isdir(person_dir):
            continue

        person_encodings = []
        person_images = []

        for image_name in os.listdir(person_dir):
            image_path = os.path.join(person_dir, image_name)

            try:
                # Process original image
                results = preprocessor.process_image(image_path, augment=False)

                if not results:
                    print(f"No valid faces found in {image_path}")
                    continue

                # Use the largest face
                largest_face = max(results, key=lambda x:
                    (x[2][2]-x[2][0]) * (x[2][1]-x[2][3]))

                person_images.append(largest_face[0])
                person_encodings.append(largest_face[1])

                # Generate augmented versions
                for _ in range(augmentation_count):
                    aug_results = preprocessor.process_image(image_path, augment=True)
                    if aug_results:
                        largest_aug_face = max(aug_results, key=lambda x:
                            (x[2][2]-x[2][0]) * (x[2][1]-x[2][3]))
                        person_images.append(largest_aug_face[0])
                        person_encodings.append(largest_aug_face[1])

            except Exception as e:
                print(f"Error processing {image_path}: {str(e)}")
                continue

        if person_encodings:
            data_by_person[person_name] = {
                'encodings': np.array(person_encodings),
                'images': person_images
            }

    return data_by_person

class FaceRecognitionModel:
    def __init__(self, kernel='linear', max_epochs=100, early_stopping_patience=5):
        self.kernel = kernel
        self.max_epochs = max_epochs
        self.patience = early_stopping_patience
        self.classifier = None
        self.label_encoder = LabelEncoder()
        self.training_history = {
            'train_accuracy': [],
            'val_accuracy': [],
            'train_loss': [],
            'val_loss': []
        }

    def train_epoch(self, X_train, y_train, X_val, y_val, C=1.0):
        """Train for one epoch and return metrics"""
        # Train model
        classifier = SVC(kernel=self.kernel, probability=True, C=C)
        classifier.fit(X_train, y_train)

        # Calculate metrics
        train_acc = classifier.score(X_train, y_train)
        val_acc = classifier.score(X_val, y_val)

        # Calculate loss (using decision function as proxy for loss)
        train_loss = -np.mean(np.max(classifier.decision_function(X_train), axis=1))
        val_loss = -np.mean(np.max(classifier.decision_function(X_val), axis=1))

        return classifier, train_acc, val_acc, train_loss, val_loss

    def train(self, data_by_person, model_save_path):
        """Train model with validation and early stopping"""
        # Prepare data
        all_encodings = []
        all_labels = []

        for person_name, data in data_by_person.items():
            all_encodings.extend(data['encodings'])
            all_labels.extend([person_name] * len(data['encodings']))

        X = np.array(all_encodings)
        y = np.array(all_labels)

        # Encode labels
        y_encoded = self.label_encoder.fit_transform(y)

        # Create stratified k-fold
        skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

        best_val_acc = 0
        patience_counter = 0
        best_model = None

        # Use first fold for training/validation split
        train_idx, val_idx = next(skf.split(X, y_encoded))
        X_train, X_val = X[train_idx], X[val_idx]
        y_train, y_val = y_encoded[train_idx], y_encoded[val_idx]

        print("\nStarting training with validation:")
        print("=" * 50)

        for epoch in range(self.max_epochs):
            # Train for one epoch
            classifier, train_acc, val_acc, train_loss, val_loss = self.train_epoch(
                X_train, y_train, X_val, y_val
            )

            # Store metrics
            self.training_history['train_accuracy'].append(train_acc)
            self.training_history['val_accuracy'].append(val_acc)
            self.training_history['train_loss'].append(train_loss)
            self.training_history['val_loss'].append(val_loss)

            # Print progress
            print(f"Epoch {epoch+1}/{self.max_epochs}")
            print(f"Train Accuracy: {train_acc:.4f} - Val Accuracy: {val_acc:.4f}")
            print(f"Train Loss: {train_loss:.4f} - Val Loss: {val_loss:.4f}")
            print("-" * 50)

            # Early stopping check
            if val_acc > best_val_acc:
                best_val_acc = val_acc
                best_model = classifier
                patience_counter = 0
            else:
                patience_counter += 1

            if patience_counter >= self.patience:
                print(f"\nEarly stopping triggered at epoch {epoch+1}")
                break

        self.classifier = best_model

        # Save model and training history
        with open(model_save_path, 'wb') as f:
            pickle.dump({
                'classifier': self.classifier,
                'label_encoder': self.label_encoder,
                'training_history': self.training_history
            }, f)

        # Plot training history
        self.plot_training_history()

        # Final evaluation
        self.evaluate_model(X_train, y_train, X_val, y_val)

        return self.classifier

    def plot_training_history(self):
        """Plot training and validation metrics"""
        plt.figure(figsize=(12, 4))

        # Plot accuracy
        plt.subplot(1, 2, 1)
        plt.plot(self.training_history['train_accuracy'], label='Train Accuracy')
        plt.plot(self.training_history['val_accuracy'], label='Validation Accuracy')
        plt.title('Model Accuracy over Epochs')
        plt.xlabel('Epoch')
        plt.ylabel('Accuracy')
        plt.legend()

        # Plot loss
        plt.subplot(1, 2, 2)
        plt.plot(self.training_history['train_loss'], label='Train Loss')
        plt.plot(self.training_history['val_loss'], label='Validation Loss')
        plt.title('Model Loss over Epochs')
        plt.xlabel('Epoch')
        plt.ylabel('Loss')
        plt.legend()

        plt.tight_layout()
        plt.savefig('training_history.png')
        plt.close()

    def evaluate_model(self, X_train, y_train, X_val, y_val):
        """Print detailed evaluation metrics"""
        print("\nFinal Model Evaluation:")
        print("=" * 50)

        # Training set metrics
        y_train_pred = self.classifier.predict(X_train)
        print("\nTraining Set Metrics:")
        print(classification_report(y_train, y_train_pred))

        # Validation set metrics
        y_val_pred = self.classifier.predict(X_val)
        print("\nValidation Set Metrics:")
        print(classification_report(y_val, y_val_pred))

def train_face_recognition_model(dataset_path, model_save_path, augmentation_count=2):
    """Main training function"""
    print("Initializing preprocessor...")
    preprocessor = FacePreprocessor(min_face_size=(30, 30), blur_background=True)

    print("\nLoading and augmenting dataset...")
    data_by_person = load_balanced_dataset(dataset_path, preprocessor, augmentation_count)

    print("\nInitializing model...")
    model = FaceRecognitionModel(max_epochs=100, early_stopping_patience=5)

    print("\nStarting training...")
    classifier = model.train(data_by_person, model_save_path)

    return classifier

model_path = "./model_final.pkl"
predictor = FaceRecognitionPredictor(model_path)

# image_path = "/kaggle/input/testest/Will.jpg"
# prediction, confidence = predictor.predict_single_image(image_path)
# print(f"Predicted Identity: {prediction}, Confidence: {confidence*100}")