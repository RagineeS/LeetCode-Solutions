class Solution:
    def toggleLightBulbs(self, bulbs):     #tc - o(n), sc - o(1)
        arr = [False] * 101
        for bulb in bulbs:
            arr[bulb] = not arr[bulb]
        result = []
        for i in range(1, 101):
            if arr[i]:
                result.append(i)
        return result