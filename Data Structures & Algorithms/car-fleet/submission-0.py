class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # Pair each car's position with its speed (python: list comprehension)
        pairs = [[p, s] for p, s in zip(position, speed)]

        # Sort the cars in descending order of position (closest to target first)
        sorted_pairs = sorted(pairs)[::-1]

        # Stack to easily compare each car's tiem with the fleet ahead of it
        stack = []

        for p, s in sorted_pairs:
            # Time it takes to reach the target
            time = (target - p) / s     # Decimal division
            stack.append(time)
            # If new car's time is <= car ahead (the time below it in 
            # the stack), pop new time
            # (because new car merges with slower car/fleet ahead of it)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()

        # Number of remaining times in the stack equals number of fleets
        return len(stack)


        