from collections import deque

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        student_queue = deque()
        # use stack as LIFO makes popping last elem O(1)
        sandwich_stack = [] * len(sandwiches)

        # loop to add queue value and list value
        for i in range(len(students)):
            student_queue.append(students[i]) 
            sandwich_stack.append(sandwiches[len(students) - i - 1])

        # check if student rejected more than sandwich list
        last_rejected_count = 0
        
        while student_queue and last_rejected_count < len(sandwich_stack):
            if sandwich_stack[-1] == student_queue[0]:
                student_queue.popleft()
                sandwich_stack.pop() # pop last elem

                # reset as no rejection
                last_rejected_count = 0
            else:
                last_rejected_count += 1
                student_queue.append(student_queue.popleft())

        return len(sandwich_stack)



        # worst case O(n^2) to loop whole queue list to know all
        # n students are unable to eat top sandwich 
