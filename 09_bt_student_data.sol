// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract StudentData {
    struct Student {
        uint rollNo;
        string name;
        uint marks;
    }

    Student[] private students;
    address public owner;

    event EtherReceived(address sender, uint amount);
    event FallbackCalled(address sender, uint amount, bytes data);

    constructor() {
        owner = msg.sender;
    }

    function addStudent(uint _rollNo, string memory _name, uint _marks) public {
        require(msg.sender == owner, "Only owner can add");
        students.push(Student(_rollNo, _name, _marks));
    }

    function getStudent(uint index) public view returns (uint, string memory, uint) {
        require(index < students.length, "Invalid index");
        Student memory s = students[index];
        return (s.rollNo, s.name, s.marks);
    }

    function totalStudents() public view returns (uint) {
        return students.length;
    }

    receive() external payable {
        emit EtherReceived(msg.sender, msg.value);
    }

    fallback() external payable {
        emit FallbackCalled(msg.sender, msg.value, msg.data);
    }
}
