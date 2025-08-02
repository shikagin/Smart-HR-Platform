import React ,{ useState} from 'react'
import { IoIosRadioButtonOn } from "react-icons/io";

function Attendance() {

    // Function to fetch employee attendance stats from a backend API
    const fetchStates= async ()=>{
        try {
            const response = await fetch("") // Replace with actual API endpoint
            const data = await response.json()
            console.log("Fetched Stats:", data) // Log the fetched data for debugging
            return data
        } catch (error) {
            console.error("err fetching states ", error) // Log any errors encountered during the fetch
            return null // Return null in case of an error
        }
    }

    // Static employee data for demonstration purposes
    const employee = { 
        WorkingDays: '12', // Number of days the employee worked
        Leave: '2', // Number of leave days taken by the employee
        Overtime: '12', // Number of overtime hours worked
        Abscences: '12111111' // Number of absences
    }

    return (
        <div className="bg-[#F5F5F5] h-screen pl-72 pt-24 pr-14 pb-10">
            <div className="bg-white rounded-2xl h-full p-10 flex flex-col w-full">
                {/* Header with an icon and title */}
                <div className="flex items-center justify-start mb-4">
                    <IoIosRadioButtonOn className="text-green-500 mr-2 text-lg" />
                    <h2 className="text-lg font-bold">Attendance</h2>
                </div>

                {/* Form displaying attendance stats */}
                <form className="space-y-8">

                    {/* WorkingDays */}
                    <div className="flex gap-3 pl-4 pt-2 pb-2 items-center bg-[#E3EDF9] text-[#4D587F] h-[6vh] rounded-[6px]">
                        <p>Working Days</p>
                        <p className='ml-8'>{employee.WorkingDays}</p> {/* Display working days */}
                    </div>

                    {/* Leave */}
                    <div className="flex gap-30 pl-4 pt-2 pb-2 bg-[#E3EDF9] text-[#4D587F] h-[6vh] rounded-[6px]">
                        <p>Leave</p>
                        <p className='ml-8'>{employee.Leave}</p> {/* Display leave days */}
                    </div>

                    {/* Overtime */}
                    <div className="flex gap-3 pl-4 pt-2pb-2 items-center bg-[#E3EDF9] text-[#4D587F] h-[6vh] rounded-[6px]">
                        <p>Overtime</p>
                        <p className='ml-8'>{employee.Overtime}</p> {/* Display overtime hours */}
                    </div>

                    {/* Abscences */}
                    <div className="flex gap-3 pl-4 pt-2 pb-2 items-center bg-[#E3EDF9] text-[#4D587F] h-[6vh] rounded-[6px]">
                        <p>Absences</p>
                        <p className='ml-8'>{employee.Abscences}</p> {/* Display absences */}
                    </div>

                </form>
            </div>
        </div>
    )
}

export default Attendance