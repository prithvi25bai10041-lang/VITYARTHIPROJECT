Project: Digit Origin Mapper  
Developer: Prithvi Sikarwar  
Date: November 2025

Problem Statement

The Inspiration:  
I've always been fascinated by the patterns hidden within numbers. One day while writing out number sequences, I noticed something interesting \- when you break numbers into individual digits, it becomes really hard to track where each digit originally came from. This sparked an idea: what if I could build a tool that solves this exact problem?

The Core Challenge:  
When we take numbers from 1 to N and break them into individual digits, we create a long sequence where the connection to original numbers gets lost. For example, in the digit sequence from numbers 1-12:

Original numbers: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12  
Digit sequence:   1, 2, 3, 4, 5, 6, 7, 8, 9, 1, 0, 1, 1, 1, 2

If I look at the 10th digit (which is '0'), I can't immediately tell that it came from the number 10\. This mapping problem is what I set out to solve.

What I Wanted to Achieve:  
I wanted to create a program that not only generates these digit sequences but also maintains perfect memory of where each digit originated. The goal was to make it intuitive enough that anyone could use it without technical knowledge.

My Target Users:  
\- Students learning about number patterns  
\- Teachers looking for interactive math examples  
\- Anyone curious about numerical relationships  
\- Fellow programmers interested in clean problem-solving

The Solution Scope:  
I decided to build a console application that:  
✓ Takes any positive integer as input  
✓ Generates the complete digit sequence from 1 to that number  
✓ Maintains a perfect mapping between digits and their source numbers  
✓ Allows instant lookup of any digit's origin  
✓ Handles user errors gracefully  
✓ Provides clear, immediate feedback

What I'm Not Building (Yet):  
\- No graphical interface in this version  
\- No persistence of generated sequences  
\- No batch processing capabilities  
\- No support for negative numbers or decimals

My Success Criteria:  
\- Perfect accuracy in digit-origin mapping  
\- Smooth user experience with clear prompts  
\- Robust error handling  
\- Clean, maintainable code that I can build upon  
\- Educational value for understanding number sequences

The Personal Challenge:  
This project represents my journey into understanding how to maintain relationships between data while keeping the implementation simple and accessible. It's not just about the code \- it's about creating something that makes number theory approachable and fun for everyone.

Why This Matters to Me:  
As someone who loves both teaching and programming, I wanted to build a bridge between mathematical concepts and practical implementation. This tool demonstrates how we can solve real puzzles through careful programming and clear thinking.  
