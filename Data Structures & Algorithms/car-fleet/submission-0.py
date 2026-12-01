class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        """
        Understand: Given 2 arrays where position[i] is position of the ith car and speed[i] is its speed.

                    - Car can only catch up and stay at the same speed as the one infront of it
                    - Car is apart of fleet if it catches up to it before reaching target

        Match
        Plan: I can go in some sorted order possibly ascending and chekc each cars time of arrival and combine based on if the ETA of the car before it is shorter than the one infront of them, delete the previous then count the length of that recorded table. In this case I should go in descending order
        Implement
        Review
        Evaluate
        """

        cars = [[p, s] for p, s in zip(position, speed)]
        etaStack = []

        for p, s in sorted(cars)[::-1]:
            etaStack.append((target - p) / s) 

            if len(etaStack) >= 2 and etaStack[-1] <= etaStack[-2]:
                etaStack.pop()

        
        return len(etaStack)


        