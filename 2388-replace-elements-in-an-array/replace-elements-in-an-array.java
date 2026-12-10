import java.util.HashMap;
import java.util.Map;

class Solution {
    public int[] arrayChange(int[] nums, int[][] operations) {
        // Map to store value -> index in nums
        Map<Integer, Integer> map = new HashMap<>();
        for (int i = 0; i < nums.length; i++) {
            map.put(nums[i], i);
        }
        
        // Process each replacement operation
        for (int[] op : operations) {
            int oldVal = op[0];
            int newVal = op[1];
            
            int index = map.get(oldVal);
            nums[index] = newVal;
            
            // Update map with new value's index
            map.put(newVal, index);
        }
        
        return nums;
    }
}