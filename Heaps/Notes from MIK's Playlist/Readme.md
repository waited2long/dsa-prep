[Playlist Link](https://www.youtube.com/watch?v=jnj87BSi9Is&list=PLpIkg8OmuX-IkxvvfOeZp-Ot0UWHMGAT-)

**Q1. Find the median of elements in a data stream [(LeetCode 295\)](https://leetcode.com/problems/find-median-from-data-stream/description/?envType=study-plan-v2&envId=top-interview-150) IMPORTANT:** You are given an array of elements, and you need to imagine that you will receive them one by one, like they are being streamed. Each time you receive a new element, how do you find the median of all the elements that you have?

Answer: A brute force would involve sorting your elements each time a new element is received, and then calculating the median value based on the number of elements. (Median differs for an odd and even count of elements).  
A better approach would be to use two heaps: one max heap and one min heap. The max heap should contain the first half of elements, and the min heap should contain the second half. When the number of elements is even, both heaps should have an equal number of elements; and when the number of elements is odd, the max heap containing the left half of elements should have one more element than the min heap. This means that the number of elements also has to be tracked.   
When a new element is received, the heap that the element goes to is decided by comparing the element to the values obtained by popping (or peeking) elements of both heaps (in Python, the heap can be peeked using heap\[0\]), and maintaining the aforementioned policy of heap lengths.

**Q2. Sort characters by frequency ([LeetCode 451](https://leetcode.com/problems/sort-characters-by-frequency/description/)):** Count the frequencies of characters in a given string, and construct an output string based on the character frequencies in descending order.

Answer: Just count the character frequencies and sort the (frequency, character) pairs. Yes, a heap can be used for this purpose, but it doesn’t really provide an advantage in terms of time complexity. Heaps are particularly useful when the entire input does not need to be sorted, like in the previous question.

**Q3. Remove stones to minimize the total ([LeetCode 1962](https://leetcode.com/problems/remove-stones-to-minimize-the-total/description/)):** Given n piles of stones represented as an array of integers, perform k operations on the array, where each operation involves choosing any pile and removing floor(piles\[i\] / 2\) from the pile. Return the least possible total number of stones in the array after k operations.

Answer: A brute force approach would involve searching the maximum element in the array k times, leading to a complexity of O(n.k).  
A better approach would be to use a max heap to track the largest value in the array. Obtaining the largest element takes O(1) time, and inserting a value back into the heap takes O(log n) time. This reduces the time complexity of performing k operations to O(k log n). Finally, we will need another pass to add the values up. Remember that the heapq library in Python only offers a min heap, which can be used as a max heap by storing negated values instead.

**Q4. Single-threaded CPU ([LeetCode 1834](https://leetcode.com/problems/single-threaded-cpu/description/)):** You are given a list of tasks, where each task is represented as a pair {enqueue\_time, duration}. There is a single-threaded CPU that can process at most one task at a time and will act in the following way:

* If the CPU is idle and there are no available tasks to process, the CPU remains idle.  
* If the CPU is idle and there are available tasks, the CPU will choose the one with the shortest processing time.   
* If multiple tasks have the same shortest processing time, it will choose the task with the smallest index.  
* Once a task is started, the CPU will process the entire task without stopping. The CPU can finish a task then start a new one instantly.

Return the order in which the CPU will process the tasks.

Answer: It may be that the given tasks are not sorted in ascending order of enqueueing time, so that has to be taken care of first. In that case, make sure that the original indices are preserved.   
A variable is needed to track the time. At any point in time, check if any tasks are ready, and if they are, just pick the one with the shortest duration.  
This is where a heap comes in handy. As tasks are processed and new tasks come in, a min heap returns the one with the shortest duration without the need to sort the list of available tasks. The implementation can be tricky, so ensure that the aforementioned rules are followed. 

**Q5. Last Stone Weight ([LeetCode 1046](https://leetcode.com/problems/last-stone-weight/description/)):** You are given an array of numbers that represent the weights of stones. As long as there is more than one stone, pick the two largest stones and compare their weights. If they weigh the same, do nothing. If they weigh different, push the absolute difference of their weights back to the array. If there is only one stone left, return its weight, otherwise return 0\.

Answer: A naive approach would involve sorting the array in each turn, getting the last two elements, and pushing back another element if applicable. Sorting takes O(n log n), and this process is repeated n times.   
A better approach would be to build a max heap from the given array. This would take O(n log n) time once, and O(log n) each time an element is inserted back into the array. 

**Q6. Top K frequent elements ([LeetCode 347](https://leetcode.com/problems/top-k-frequent-elements/description/)):** Given an integer array nums and an integer k, return the k most frequent elements. You may return the answer in any order. It is guaranteed that the answer is unique.

Answer: Whenever the frequency of elements in an array is required, think of a hashmap. Once the frequencies have been counted, the solution can be brute forced by sorting.   
A better approach would be to use a min heap and pop elements whenever the heap size exceeds K. Recall Aditya Verma’s advice: Use a min heap if you want the K largest elements, and vice versa.  
An even better solution for this question is to use Bucket sort, which takes O(n) time.

**Q7. K-th largest element in a stream ([LeetCode 703](https://leetcode.com/problems/kth-largest-element-in-a-stream/description/)):** You are given one of those classes that has a method which is called multiple times to simulate data coming in a stream. Return the K-th largest element among all numbers intercepted so far, whenever a new number is accepted via the stream. 

Answer:  This can be brute forced by using a vector to store all elements and making a pass over all elements to find the maximum.  
The space complexity can be improved to O(k) by using a min heap. Pop the smallest element whenever the size of the heap exceeds k. The top of the heap is the k-th largest element. The time complexity is O(1) to find the k-th largest element and O(log k) to insert an element.

**Q8. Maximum subsequence score ([LeetCode 2542](https://leetcode.com/problems/maximum-subsequence-score/description/)) IMPORTANT** : You are given two arrays of equal length and an integer K. You can pick any combination of k indices. The score of the combination follows a formula, which is the sum of the elements at those indices in the first array multiplied by the minimum element among all the elements at those indices in the second array. Concisely, if k is 3 and the chosen indices are 1, 2, and 3, then the score is (nums1\[1\] \+ nums1\[2\] \+ nums1\[3\]) \* min(nums2\[1\], nums2\[2\], nums2\[3\]). Return the maximum score.

Answer: One approach is to solve this using recursion. Call a recursive function that takes the current index as input, along with the sum so far, the minimum so far, and the number of elements left to pick (alongside the other obvious inputs). At each index, you can either pick the element, or not pick the element, and call the function recursively using the adjusted parameters. This is a brute force approach, and will certainly TLE, given the constraints.  
The optimized solution uses a clever trick for this particular problem, and it’s worth revising this question before an interview. The idea is to fix the minimum element in nums2, so we only have to focus on maximizing the sum of k elements from nums1. This can be done by combining the elements of both arrays as pairs, and sorting them in descending order of the second element.   
Then, compute the score of the first k elements by maintaining a min heap (remember, we want the largest elements to maximize the sum), and start a loop from the k-th index till the end of the array. By traversing the loop, we are adjusting our minimum value, and inserting elements from nums1 into our min heap and popping as necessary, and then computing the score.  
This approach takes O(n log n) to sort the arrays, and then another O(n.k) to traverse the array if we add the elements in the heap in every iteration, or O(n) if we maintain a running sum. 

