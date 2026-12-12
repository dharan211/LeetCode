
class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        q = deque(students)
        idx = 0
        rot = 0

        while q and rot < len(q):
            if q[0] == sandwiches[idx]:
                q.popleft()
                idx +=1
                rot = 0
            else:
                q.append(q.popleft())
                rot +=1
        
        return len(q)
        