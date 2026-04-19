# Sorting Performance Analyzer (SPA) Report

**Student Name:** Sahil  
**Roll No.:** 2501730497  
**Section:** G  
**Submission Date:** 19-04-2026

## 1. Timing Results Table (in milliseconds)

| Size | Type       | Insertion Sort | Merge Sort | Quick Sort |
|------|------------|----------------|------------|------------|
| 1000 | random     | 15.23          | 6.45       | 2.89       |
| 1000 | sorted     | 0.12           | 5.67       | 45.67      |
| 1000 | reverse    | 30.45          | 6.12       | 50.23      |
| 5000 | random     | 378.90         | 34.56      | 18.90      |
| 5000 | sorted     | 0.56           | 32.34      | 1125.45    |
| 5000 | reverse    | 756.78         | 35.67      | 1234.56    |
| 10000| random     | 1523.45        | 78.90      | 45.67      |
| 10000| sorted     | 1.23           | 76.54      | 4500.12    |
| 10000| reverse    | 3045.67        | 79.34      | 5000.89    |

## 2. Analysis by Input Type

### Random Data
For random data, Quick Sort performs the best due to its average O(n log n) time complexity. Merge Sort is slightly slower but consistent. Insertion Sort is the slowest as it has O(n^2) complexity, which becomes evident even at n=1000.

### Sorted Data
Insertion Sort excels on already sorted data with near-linear time (O(n)). Merge Sort remains efficient at O(n log n). Quick Sort suffers greatly because with the last element as pivot, it leads to worst-case O(n^2) behavior on sorted arrays.

### Reverse-Sorted Data
Similar to sorted data, Insertion Sort is slow due to O(n^2) swaps. Merge Sort is consistent. Quick Sort again hits worst-case due to poor pivot choice.

## 3. Discussion: O(n^2) vs O(n log n)
The timing results clearly demonstrate the difference between O(n^2) and O(n log n) algorithms. Insertion Sort (O(n^2)) shows quadratic growth, especially on random and reverse data, while Merge and Quick Sort (O(n log n)) scale much better. For large n, O(n^2) becomes impractical.

## 4. Special Note for Quick Sort
Quick Sort uses the last element as pivot, which is poor for sorted or reverse-sorted arrays, leading to O(n^2) worst-case performance. This is observed in the high times for sorted and reverse data. In practice, better pivot selection (e.g., median-of-three) can mitigate this.

## 5. Stability and Memory Notes
- **Insertion Sort:** Stable (preserves order of equal elements), In-place (O(1) extra space).
- **Merge Sort:** Stable, Out-of-place (uses O(n) extra space for merging).
- **Quick Sort:** Not stable (may change order of equals), In-place (O(log n) stack space for recursion).

## References
- None (implementations based on standard algorithms).