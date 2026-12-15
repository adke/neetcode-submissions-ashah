class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        meetings.sort()
        avail = [i for i in range(n)]
        heapq.heapify(avail)
        used = []
        heapq.heapify(used)
        count = [0] * n

        for start, end in meetings:
            while used and used[0][0] <= start:
                _, room = heapq.heappop(used)
                heapq.heappush(avail, room)

            if not avail:
                # for simulation purposes, we will pull the used
                # room with the earliest end time
                endtime, room = heapq.heappop(used)
                end = endtime + (end - start)
                heapq.heappush(avail, room)

            room = heapq.heappop(avail)
            count[room] += 1
            heapq.heappush(used, [end, room])

        return count.index(max(count))

