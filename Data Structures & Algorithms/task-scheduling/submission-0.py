from collections import Counter, deque
import heapq

class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        d = Counter(tasks)
        heap = [(-val, key) for key, val in d.items()]
        heapq.heapify(heap)

        q = deque()
        time = 0
        while heap or q:
            time += 1
            if heap:
                task_val, task_key = heapq.heappop(heap)
                task_val += 1
                if task_val < 0:
                    q.append((task_val, task_key, time + n))
            if q and q[0][2] <= time:
                q_task_val, q_task_key, _ = q.popleft()
                heapq.heappush(heap, (q_task_val, q_task_key))
        return time