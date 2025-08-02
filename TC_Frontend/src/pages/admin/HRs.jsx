import React, { useState } from 'react';
import Profilpic from '../../assets/Group.svg'; // Import the profile picture
import Popup from "../../components/Popup"; // Import the Popup component
import ModifyPopup from "../../components/ModifyPopup"; // Import the ModifyPopup component
import { AiOutlineInfoCircle } from 'react-icons/ai'; // Import the info icon
import { FiEdit } from 'react-icons/fi'; // Import the edit icon
import { MdDelete } from 'react-icons/md'; // Import the delete icon

function HRs() {
  // State to manage the selected employee data for the popup or modify action
  const [employeeData, setemployeeData] = useState({
    firstName: '',
    lastName: '',
    phoneNumber: '',
    email: '',
    role: '',
  });

  // State to toggle the visibility of the popup
  const [isPopupVisible, setIsPopupVisible] = useState(false);

  // State to toggle the visibility of the modify popup
  const [isModifyPopupVisible, setIsModifyPopupVisible] = useState(false);

  // Function to toggle the popup for viewing employee details
  const togglePopup = (firstName, lastName, phoneNumber, email, role) => {
    // Set the employee data to display in the popup
    setemployeeData({ firstName, lastName, phoneNumber, email, role });
    // Toggle the popup visibility
    setIsPopupVisible(!isPopupVisible);
  };

  // Function to toggle the modify popup for editing employee details
  const toggleModifyPopup = (firstName, lastName, phoneNumber, email, role) => {
    // Set the employee data to edit in the modify popup
    setemployeeData({ firstName, lastName, phoneNumber, email, role });
    // Toggle the modify popup visibility
    setIsModifyPopupVisible(!isModifyPopupVisible);
  };

  // Function to handle saving updated employee data
  const handleSave = (updatedEmployee) => {
    console.log("Updated Employee:", updatedEmployee);
    // Add logic to update the employee details in the database or state
  };

  // Function to delete an HR
  const deleteHR = () => {
    // Add logic to delete the selected HR
  };

  // Sample data for HRs
  const hrs = [
    {
      firstName: 'bsj ',
      lastName: 'nadine',
      phoneNumber: '036hxxxxxxxxxxxxx789900000',
      email: 'ssss@xxx.com',
      role: 'RH'
    },
    {
      firstName: 'bsj ',
      lastName: 'nadine',
      phoneNumber: '036hxxxxxxxxxxxxx789900000',
      email: 'ssss@xxx.com',
      role: 'RH'
    },
    {
      firstName: 'bsj ',
      lastName: 'nadine',
      phoneNumber: '036hxxxxxxxxxxxxx789900000',
      email: 'ssss@xxx.com',
      role: 'RH'
    },
    {
      firstName: 'bsj ',
      lastName: 'nadine',
      phoneNumber: '036hxxxxxxxxxxxxx789900000',
      email: 'ssss@xxx.com',
      role: 'RH'
    },
    {
      firstName: 'bsj ',
      lastName: 'nadine',
      phoneNumber: '036hxxxxxxxxxxxxx789900000',
      email: 'ssss@xxx.com',
      role: 'RH'
    },
    {
      firstName: 'bsj ',
      lastName: 'nadine',
      phoneNumber: '036hxxxxxxxxxxxxx789900000',
      email: 'ssss@xxx.com',
      role: 'RH'
    }
  ];

  return (
    <div className='bg-[#F5F5F5] h-screen pl-72 pt-24 pr-14 pb-10'>
      {/* Container for the HR list */}
      <div className='bg-white rounded-2xl h-full p-10 flex flex-col w-full'>
        <p className='font-bold text-2xl mb-2'>HRs List</p>
        {/* Scrollable container for the HR items */}
        <div className='overflow-y-auto h-[calc(100%-4rem)]'>
          {hrs.map((item, index) => (
            <div key={index} className='flex flex-row justify-between mx-4 my-5 rounded-2xl bg-color2 py-2 px-4'>
              {/* HR item details */}
              <div className='flex flex-row items-center'>
                <img src={Profilpic} alt="Profile" className='w-7 h-7 object-contain my-2 pr-2' />
                <p className='py-2'>{item.firstName} {item.lastName}</p>
              </div>
              {/* Action icons */}
              <div className='flex flex-row space-x-4 place-items-center'>
                {/* Info icon to view details */}
                <AiOutlineInfoCircle
                  className='text-black text-2xl cursor-pointer'
                  onClick={() => togglePopup(item.firstName, item.lastName, item.phoneNumber, item.email, item.role)}
                />
                {/* Edit icon to modify details */}
                <FiEdit
                  className='text-black text-2xl cursor-pointer'
                  onClick={() => toggleModifyPopup(item.firstName, item.lastName, item.phoneNumber, item.email, item.role)}
                />
                {/* Delete icon to delete HR */}
                <MdDelete
                  className='text-color6 text-2xl cursor-pointer'
                  onClick={deleteHR}
                />
                {/* Popup component for viewing details */}
                {isPopupVisible && (
                  <Popup
                    isVisible={isPopupVisible}
                    onClose={() => togglePopup(null)} // Close popup
                    content={employeeData}
                  />
                )}
                {/* ModifyPopup component for editing details */}
                {isModifyPopupVisible && (
                  <ModifyPopup
                    isVisible={isModifyPopupVisible}
                    onClose={toggleModifyPopup}
                    content={employeeData}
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

export default HRs;
