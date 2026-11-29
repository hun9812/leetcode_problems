class Solution:
    def minSwaps(self, s: str) -> int:
        start_with_0_wrong_seq_for_0 = 0
        start_with_0_wrong_seq_for_1 = 0
        start_with_1_wrong_seq_for_0 = 0
        start_with_1_wrong_seq_for_1 = 0
        count_0 = 0
        count_1 = 0

        for i in range(len(s)):
            if s[i] == "0":
                count_0 += 1
                if i % 2 == 0:
                    start_with_1_wrong_seq_for_0 += 1
                else:
                    start_with_0_wrong_seq_for_0 += 1
            else:
                count_1 += 1
                if i % 2 == 0:
                    start_with_0_wrong_seq_for_1 += 1
                else:
                    start_with_1_wrong_seq_for_1 += 1

                
        if abs(count_0 - count_1) > 1:
            return -1
        if count_0 == count_1:
            return min(
                max(start_with_1_wrong_seq_for_0, start_with_1_wrong_seq_for_1),
                max(start_with_0_wrong_seq_for_0, start_with_0_wrong_seq_for_1))
        
        if count_0 > count_1:
            return max(start_with_0_wrong_seq_for_0, start_with_0_wrong_seq_for_1)
        else:
            return max(start_with_1_wrong_seq_for_0, start_with_1_wrong_seq_for_1)