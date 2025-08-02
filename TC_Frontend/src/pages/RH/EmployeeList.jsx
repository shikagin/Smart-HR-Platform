import React, { useState } from 'react';
import Popup from "../../components/Popup";
import Profilpic from '../../assets/Group.svg';
import { FaInfoCircle, FaClock, FaChartBar, FaRegCalendarCheck } from 'react-icons/fa';
import Attendence from '../../components/Attendence';
import ChartsPopup from '../../components/ChartsPopup';

function EmployeeList() {
    const [employeeData, setemployeeData] = useState({
        firstName: '',
        lastName: '',
        phoneNumber: '',
        email: '',
        role: '',
    });

    const [isPopupVisible, setIsPopupVisible] = useState(false);

    const togglePopup = (firstName, lastName, phoneNumber, email, role) => {
        setemployeeData({ firstName, lastName, phoneNumber, email, role });
        setIsPopupVisible(!isPopupVisible);
    };

    const [isAttendVisible, setIsAttendVisible] = useState(false);
    const [attendData, setattendData] = useState({
        WorkingDays: '',
        Leave: '',
        Overtime: '',
        Abscences: '',
    });

    const toggleAttend = (WorkingDays, Leave, Overtime, Abscences) => {
        setattendData({ WorkingDays, Leave, Overtime, Abscences });
        setIsAttendVisible(!isAttendVisible);
    };

    const [isChartsPopupVisible, setIsChartsPopupVisible] = useState(false);

    const toggleChartsPopup = (WorkingDays, Leave, Overtime, Abscences) => {
        setChartsData({ WorkingDays, Leave, Overtime, Abscences })
        setIsChartsPopupVisible(!isChartsPopupVisible);
    };

    const [chartsData, setChartsData] = useState({
      WorkingDays: '',
      Leave: '',
      Overtime: '',
      Abscences: '',
  });


    const employee = [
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
      },
     ];

    return (
        <div className="bg-[#F5F5F5] h-screen pl-72 pt-24 pr-14 pb-10">
            <div className="bg-white rounded-2xl h-full p-10 flex flex-col w-full">
                <p className="font-bold text-2xl mb-2">Employee list</p>
                <div className="overflow-y-auto h-[calc(100%-4rem)]">
                    {employee.map((item, index) => (
                        <div
                            key={index}
                            className="gap-3 flex flex-row justify-between mx-4 my-5 rounded-2xl bg-color2 py-2 px-4"
                        >
                            <div className="flex flex-row justify-between">
                                <img
                                    src={Profilpic}
                                    alt="pic"
                                    className="w-7 h-7 object-contain my-2 pr-2"
                                />
                                <p className="mt-3">{`Employee ${index + 1}`}</p>
                            </div>
                            <div className="flex flex-row justify-between gap-1">
                                <button
                                    className="px-2 py-1 rounded-xl bg-transparent text-black"
                                    onClick={() =>
                                        togglePopup(
                                            item.firstName,
                                            item.lastName,
                                            item.phoneNumber,
                                            item.email,
                                            item.role
                                        )
                                    }
                                >
                                    <FaInfoCircle size={20} />
                                </button>

                                <button
                                    className="px-2 py-1 rounded-xl bg-transparent text-black"
                                    onClick={() =>
                                        toggleAttend(
                                            item.WorkingDays,
                                            item.Leave,
                                            item.Overtime,
                                            item.Abscences
                                        )
                                    }
                                >
                                    <FaClock size={20} />
                                </button>

                                <button
                                    className="px-2 py-1 rounded-xl bg-transparent text-black"
                                    onClick={() => 
                                      toggleChartsPopup(
                                            item.WorkingDays,
                                            item.Leave,
                                            item.Overtime,
                                            item.Abscences
                                    )}
                                >
                                    <FaChartBar size={20} />
                                </button>

                                <button className="px-2 py-1 rounded-xl bg-transparent text-black">
                                    <FaRegCalendarCheck size={20} />
                                </button>

                                {isPopupVisible && (
                                    <Popup
                                        isVisible={isPopupVisible}
                                        onClose={() => togglePopup(null)}
                                        content={employeeData}
                                    />
                                )}

                                {isAttendVisible && (
                                    <Attendence
                                        isVisible={isAttendVisible}
                                        onClose={() => toggleAttend(null)}
                                        content={attendData}
                                    />
                                )}

                                {isChartsPopupVisible && (
                                    <ChartsPopup
                                        isVisible={isChartsPopupVisible}
                                        onClose={() => toggleChartsPopup(null)}
                                        content={chartsData}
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

export default EmployeeList;
