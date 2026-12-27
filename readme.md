# Data Structures and Algorithms in Python

Notes and small Python programs from learning data structures, algorithms and core Python concepts. Each file stands alone: open it, read the comments, run it.

**Contents:** [Getting started](#getting-started) · [Data structures](#data-structures) · [Algorithms](#algorithms) · [Practice problems](#practice-problems) · [Python basics](#python-basics) · [Notes](#notes) · [To do](#to-do)

## Getting started

You need Python 3.

```bash
git clone https://github.com/Yukesh432/DSA-learnings.git
cd DSA-learnings
python3 sorting-algorithm/selection_sort.py
```

Most files use only the standard library. A few need extra packages:

| Package | Used by |
| --- | --- |
| `numpy` | bubble sort, merge sort, `consecutive_sum.py`, `medianofsortedarray.py`, `threadPool.py`, `dijkstraAlgo.py` |
| `networkx`, `matplotlib` | `dijkstraAlgo.py` |
| `pydantic` | `pydanticDatavalidation.py` |
| `boto3` | `cloudd/lambdaa.py` |

```bash
python3 -m pip install numpy networkx matplotlib pydantic boto3
```

**Files that pause:** insertion sort, quick sort and the singly linked list call `breakpoint()` so you can step through them in the debugger (`n` for next line, `c` to continue, `q` to quit). To run them without pausing:

```bash
PYTHONBREAKPOINT=0 python3 sorting-algorithm/quick_sort.py
```

## Data structures

| Structure | Code | Operations |
| --- | --- | --- |
| Singly linked list | [singlyLinkedlist.py](linkedList/singlyLinkedlist.py) | insert at front or end, length, traverse |
| Doubly linked list | [doublyLinkedlist.py](linkedList/doublyLinkedlist.py) | insert at front, end or after a value, traverse both ways |
| Queue (Python list) | [queue_using_list.py](queue/queue_using_list.py) | enqueue, dequeue in O(n), peek |
| Queue (linked list) | [queue_using_linkedlist.py](queue/queue_using_linkedlist.py) | enqueue, dequeue in O(1), peek, size |
| Binary search tree | [binarytree.py](tree%20structure/binarytree.py) | insert (iterative) |
| Binary search tree | [binary-search.py](searching-algorithm/binary-search.py) | insert and search (recursive) |

## Algorithms

### Sorting

`n` is the number of elements. Space is the extra memory used.

| Algorithm | Best | Average | Worst | Space | Stable |
| --- | --- | --- | --- | --- | --- |
| [Bubble sort](sorting-algorithm/bubblesort.py) | O(n²)* | O(n²) | O(n²) | O(1) | Yes |
| [Selection sort](sorting-algorithm/selection_sort.py) | O(n²) | O(n²) | O(n²) | O(1) | No |
| [Insertion sort](sorting-algorithm/insertion_sort.py) | O(n) | O(n²) | O(n²) | O(1) | Yes |
| [Merge sort](sorting-algorithm/merge-sort.py) | O(n log n) | O(n log n) | O(n log n) | O(n) | No† |
| [Quick sort](sorting-algorithm/quick_sort.py) | O(n log n) | O(n log n) | O(n²) | O(log n) average, O(n) worst | No |

\* O(n) with early termination, which is in the file but commented out.<br>
† Merge sort is normally stable. This version takes the right-hand element on ties; comparing with `<=` instead of `<` would make it stable.

### Searching

[binary-search.py](searching-algorithm/binary-search.py) searches a binary search tree: O(log n) when the tree is balanced, O(n) when it is not.

## Practice problems

| Problem | Code | Approach |
| --- | --- | --- |
| Two sum | [twosum.py](twosum.py) | Check every pair, O(n²) |
| Longest common substring | [LCS.py](LCS.py) | Generate and compare all substrings |
| Median of two sorted arrays | [medianofsortedarray.py](medianofsortedarray.py) | Merge, then `numpy.median` |
| Fibonacci sequence | [fibonacci.py](fibonacci.py) | Iterative |
| Sums of adjacent elements | [consecutive_sum.py](consecutive_sum.py) | Single pass, O(n) |

## Python basics

| Topic | Code |
| --- | --- |
| Abstract classes | [abc.py](pythonBasics/abc.py) |
| First-class functions, custom `map` and `zip` | [firstclassfunction.py](pythonBasics/firstclassfunction.py) |
| Closures and `nonlocal` | [closures.py](pythonBasics/closures.py)‡ |
| Decorators | [decorators.py](pythonBasics/decorators.py) |
| Iterators and generators | [iterator.py](iterator.py) |
| `namedtuple` and sequence types | [collectionss.py](pythonBasics/collectionss.py) |
| Static and dynamic typing | [typecheck.py](pythonBasics/typecheck.py)‡ |
| Data validation with Pydantic | [pydanticDatavalidation.py](pythonBasics/pydanticDatavalidation.py)‡ |
| Threads | [multithreadingg.py](pythonBasics/multithreadingg.py) |
| Thread pools | [threadPool.py](pythonBasics/threadPool.py) |
| `os` and `shutil` | [osmodule.py](osmodule.py) |
| AWS Lambda handler | [lambdaa.py](cloudd/lambdaa.py) |

‡ Ends with an error on purpose, to show what goes wrong.

## Notes

### Linked list

A linked list stores a sequence as nodes. Each node holds **data** and a **pointer** to the next node; in a doubly linked list it also points to the previous one.

- An array uses one contiguous block of memory. Linked list nodes can be anywhere in memory.
- Inserting or removing at a known node is O(1), because nothing has to shift. Reaching a position is O(n), while an array can index it in O(1).
- Uses include stacks and queues, dynamic memory allocation, polynomial arithmetic and music playlists.

### Stack

Last in, first out (LIFO): items are added and removed at the same end. Uses include function calls, undo and matching brackets.

### Queue

First in, first out (FIFO): items are added at the rear and removed from the front. Uses include task scheduling and breadth-first search.

### Time and space complexity

Big-O notation gives an upper bound on how running time or memory grows with input size. From slowest to fastest growing:

O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2ⁿ) < O(n!)

### Dynamic programming

Dynamic programming suits problems with two properties:

- **Optimal substructure:** the best solution is built from the best solutions to its subproblems.
- **Overlapping subproblems:** the same subproblems come up repeatedly.

There are two ways to avoid recomputing them:

- **Memoization (top-down):** recurse, and cache each result.
- **Tabulation (bottom-up):** fill a table, starting from the smallest subproblems.

### P vs NP

- **P:** problems that can be solved in polynomial time.
- **NP:** problems whose solutions can be checked in polynomial time.
- **NP-complete:** the hardest problems in NP. A polynomial-time solution to any one of them would solve them all.

Whether P equals NP is still an open question.

## To do

**Started, not finished**

- [ ] [Heap sort](sorting-algorithm/heap_sort.py) and [radix sort](sorting-algorithm/radix_sort.py) (empty files)
- [ ] [Dijkstra's algorithm](searching-algorithm/dijkstraAlgo.py) (only draws a sample graph so far)
- [ ] [Add two numbers](addtwonum.py) (linked list is built, addition is not)
- [ ] [Longest palindromic substring](longestPalindromeSubstring.py) and [remove duplicates](removeDuplicates.py) (problem statements only)
- [ ] Longest common *subsequence* with dynamic programming ([LCS.py](LCS.py) describes it but finds the longest common substring)
- [ ] [osmodule.py](osmodule.py) stops partway because it copies `sortbylen.py`, which is not in the repo

**Planned**

- [ ] Stack
- [ ] Linear, interpolation and brute-force search, and binary search on a sorted list
- [ ] Monte Carlo tree search
- [ ] Permutation sort
- [ ] AVL trees and B-trees
