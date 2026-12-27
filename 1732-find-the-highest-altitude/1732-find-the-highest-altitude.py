class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        altitude = 0
        max_altitude = 0

        for i in gain:
            altitude += i
            max_altitude = max(max_altitude, altitude)

        return max_altitude