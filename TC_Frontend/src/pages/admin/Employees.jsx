import React, { useState } from 'react'; // Import React and useState for managing component state
import Profilpic from '../../assets/Group.svg'; // Import profile picture
import Popup from "../../components/Popup"; // Import Popup component
import ModifyPopup from "../../components/ModifyPopup"; // Import ModifyPopup component
import { AiOutlineInfoCircle } from 'react-icons/ai'; // Import Info icon
import { FiEdit } from 'react-icons/fi'; // Import Edit icon
import { MdDelete } from 'react-icons/md'; // Import Delete icon

function Employees() {
  // State to manage visibility of the information popup
  const [isPopupVisible, setIsPopupVisible] = useState(false);

  // State to manage visibility of the modify popup
  const [isModifyPopupVisible, setIsModifyPopupVisible] = useState(false);

  // Toggles the visibility of the information popup
  const togglePopup = () => {
    setIsPopupVisible(!isPopupVisible);
  };

  // Toggles the visibility of the modify popup
  const toggleModifyPopup = () => {
    setIsModifyPopupVisible(!isModifyPopupVisible);
  };

  // Function to handle employee deletion (logic not implemented yet)
  const deleteEmployee = () => {
    // Add delete logic here
  };

  // Function to handle saving the updated employee information
  const handleSave = (updatedEmployee) => {
    console.log("Updated Employee:", updatedEmployee);
    // Add logic to update the employee here
  };

  // Function to fetch employee states (placeholder for API call)
  const fetchStates = async () => {
    try {
      const response = await fetch(""); // Add API endpoint here
      const data = await response.json();
      console.log("Fetched Stats:", data);
      return data;
    } catch (error) {
      console.error("Error fetching states: ", error);
      return null;
    }
  };

  // Hardcoded employee data for display
  const employees = [
    { 
      firstName : 'bsj ',
      lastName   : 'nadine',
      phoneNumber:'036789900000',
      email      :'ssss@xxhhhhhhhhhx.com',
      role       :'RH',
      WorkingDays: '12',
      Leave   :'2',
      Overtime:'12',
      Abscences:'12111111'
    },
    { 
      firstName : 'bsj ',
      lastName   : 'nadine',
      phoneNumber:'036789900000',
      email      :'ssss@xxx.com',
      role       :'RH',
      WorkingDays: '12',
      Leave   :'2',
      Overtime:'12',
      Abscences:'12'
    },
    { 
      firstName : 'bsj ',
      lastName   : 'nadine',
      phoneNumber:'036789900000',
      email      :'ssss@xxx.com',
      role       :'RH',
      WorkingDays: '12',
      Leave   :'2',
      Overtime:'12',
      Abscences:'121111'
    },
    { 
      firstName : 'bsj ',
      lastName   : 'nadine',
      phoneNumber:'036789900000',
      email      :'ssss@xxx.com',
      role       :'RH',
      WorkingDays: '12',
      Leave   :'2',
      Overtime:'12',
      Abscences:'12'
    },
    { 
      firstName : 'bsj ',
      lastName   : 'nadine',
      phoneNumber:'036789900000',
      email      :'ssss@xxx.com',
      role       :'RH',
      WorkingDays: '12',
      Leave   :'2',
      Overtime:'12',
      Abscences:'12'
    },
    { 
      firstName : 'bsj ',
      lastName   : 'nadine',
      phoneNumber:'036789900000',
      email      :'ssss@xxx.com',
      role       :'RH',
      WorkingDays: '12',
      Leave   :'2',
      Overtime:'12',
      Abscences:'12'
    },
    { 
      firstName : 'bsj ',
      lastName   : 'nadine',
      phoneNumber:'036789900000',
      email      :'ssss@xxx.com',
      role       :'RH',
      WorkingDays: '12',
      Leave   :'2',
      Overtime:'12',
      Abscences:'12'
    },
    { 
      firstName : 'bsj ',
      lastName   : 'nadine',
      phoneNumber:'036789900000',
      email      :'ssss@xxx.com',
      role       :'RH',
      WorkingDays: '12',
      Leave   :'2',
      Overtime:'12',
      Abscences:'12'
    }
   ];

  return (
    <div className='bg-[#F5F5F5] h-screen pl-72 pt-24 pr-14 pb-10'>
      {/* Container for the employee list */}
      <div className='bg-white rounded-2xl h-full p-10 flex flex-col w-full'>
        <p className='font-bold text-2xl mb-2'> Employees list</p>
        {/* Scrollable container for employee cards */}
        <div className='overflow-y-auto h-[calc(100%-4rem)]'>
          {employees.map((item, index) => (
            // Each employee card
            <div key={index} className='flex flex-row justify-between mx-4 my-5 rounded-2xl bg-color2 py-2 px-4'>
              <div className='flex flex-row justify-between'>
                {/* Profile picture */}
                <img src={Profilpic} alt="pic" className='w-7 h-7 object-contain my-2 pr-2' />
                {/* Employee name */}
                <p className='py-2'>{item.firstName} {item.lastName}</p>
              </div>
              {/* Action icons: Info, Edit, Delete */}
              <div className='flex flex-row space-x-4 place-items-center'>
                {/* Information icon */}
                <AiOutlineInfoCircle
                  className='text-{#191919} text-2xl cursor-pointer'
                  onClick={togglePopup}
                />
                {/* Edit icon */}
                <FiEdit
                  className='text-{#191919} text-2xl cursor-pointer'
                  onClick={toggleModifyPopup}
                />
                {/* Delete icon */}
                <MdDelete
                  className='text-color6 text-2xl cursor-pointer'
                  onClick={deleteEmployee}
                />
                {/* Popup for information */}
                {isPopupVisible && (
                  <Popup
                    isVisible={isPopupVisible}
                    onClose={() => togglePopup(null)} // Close popup
                    content={item}
                  />
                )}
                {/* Popup for modification */}
                {isModifyPopupVisible && (
                  <ModifyPopup
                    isVisible={isModifyPopupVisible}
                    onClose={toggleModifyPopup}
                    content={item}
                    onSave={handleSave}
                  />
                )}
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

export default Employees;
