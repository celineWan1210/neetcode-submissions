class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        circular_sandwiches_count = 0
        square_sandwiches_count = 0

        # count total number of cir / square sandwiches
        for i in range(len(sandwiches)):
            if students[i] == 0:
                circular_sandwiches_count += 1
            else:
                square_sandwiches_count += 1
        
        for i in range(len(sandwiches)):
            # if either sandwich count reach 0 but needed it again
            # all remaining student wants another type (unable to eat)
            if circular_sandwiches_count == 0 and sandwiches[i] == 0:
                return square_sandwiches_count
            elif square_sandwiches_count == 0 and sandwiches[i] == 1:
                return circular_sandwiches_count
            # or neither above happen, continue decreasing student choice
            elif sandwiches[i] == 0:
                circular_sandwiches_count -= 1
            else:
                square_sandwiches_count -= 1
        

        return 0