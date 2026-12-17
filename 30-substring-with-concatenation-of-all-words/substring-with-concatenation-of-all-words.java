import java.util.*;

class Solution {
    public List<Integer> findSubstring(String s, String[] words) {
        List<Integer> result = new ArrayList<>();
        if (s == null || s.isEmpty() || words == null || words.length == 0) {
            return result;
        }

        int wordLen = words[0].length();
        int wordCount = words.length;
        int totalLen = wordLen * wordCount;

        if (s.length() < totalLen) {
            return result;
        }

        Map<String, Integer> targetCount = new HashMap<>();
        for (String w : words) {
            targetCount.put(w, targetCount.getOrDefault(w, 0) + 1);
        }

        for (int offset = 0; offset < wordLen; offset++) {
            Map<String, Integer> windowCount = new HashMap<>();
            int left = offset;
            int right = offset;
            int matched = 0;

            while (right + wordLen <= s.length()) {
                String word = s.substring(right, right + wordLen);
                right += wordLen;

                if (targetCount.containsKey(word)) {
                    windowCount.put(word, windowCount.getOrDefault(word, 0) + 1);
                    matched++;

                    // Shrink from the left if this word appears more times than allowed
                    while (windowCount.get(word) > targetCount.get(word)) {
                        String leftWord = s.substring(left, left + wordLen);
                        windowCount.put(leftWord, windowCount.get(leftWord) - 1);
                        left += wordLen;
                        matched--;
                    }

                    // All words matched in a contiguous window of length totalLen
                    if (matched == wordCount) {
                        result.add(left);

                        String leftWord = s.substring(left, left + wordLen);
                        windowCount.put(leftWord, windowCount.get(leftWord) - 1);
                        left += wordLen;
                        matched--;
                    }
                } else {
                    // Invalid word breaks the contiguous chain; reset window
                    windowCount.clear();
                    matched = 0;
                    left = right;
                }
            }
        }

        return result;
    }
}