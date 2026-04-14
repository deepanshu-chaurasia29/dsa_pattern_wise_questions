#!/usr/bin/env python3
"""Script to generate all pattern markdown files."""

patterns = {
    "two-pointers": {
        "emoji": "👆", "name": "Two Pointers",
        "hint": "When to use: sorted array, palindrome check, pair sum, remove duplicates in-place",
        "templates": "Left-right pointers, Fast-slow pointers, Read-write pointers",
        "qs": [
            ("VE","Valid Palindrome","https://leetcode.com/problems/valid-palindrome/","NeetCode"),
            ("VE","Reverse String","https://leetcode.com/problems/reverse-string/","Kunal K."),
            ("VE","Squares of a Sorted Array","https://leetcode.com/problems/squares-of-a-sorted-array/","Kunal K."),
            ("VE","Merge Sorted Array","https://leetcode.com/problems/merge-sorted-array/","Kunal K."),
            ("E","Two Sum II - Input Array Is Sorted","https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/","NeetCode"),
            ("E","Remove Duplicates from Sorted Array","https://leetcode.com/problems/remove-duplicates-from-sorted-array/","Kunal K."),
            ("E","Move Zeroes","https://leetcode.com/problems/move-zeroes/","Grind 75"),
            ("E","Is Subsequence","https://leetcode.com/problems/is-subsequence/","Grind 75"),
            ("M","3Sum","https://leetcode.com/problems/3sum/","NeetCode"),
            ("M","Container With Most Water","https://leetcode.com/problems/container-with-most-water/","NeetCode"),
            ("M","Sort Colors (Dutch Flag)","https://leetcode.com/problems/sort-colors/","Striver"),
            ("M","3Sum Closest","https://leetcode.com/problems/3sum-closest/","Striver"),
            ("M","4Sum","https://leetcode.com/problems/4sum/","Kunal K."),
            ("H","Trapping Rain Water","https://leetcode.com/problems/trapping-rain-water/","Striver"),
            ("H","Minimum Window Substring","https://leetcode.com/problems/minimum-window-substring/","Blind 75"),
        ]
    },
    "prefix-sum": {
        "emoji": "➕", "name": "Prefix Sum",
        "hint": "When to use: range sum queries, subarray sum == k, cumulative computation",
        "templates": "prefix[i] = prefix[i-1] + arr[i], hashmap for subarray sum",
        "qs": [
            ("VE","Running Sum of 1d Array","https://leetcode.com/problems/running-sum-of-1d-array/","Kunal K."),
            ("VE","Find the Highest Altitude","https://leetcode.com/problems/find-the-highest-altitude/","Kunal K."),
            ("VE","Range Sum Query - Immutable","https://leetcode.com/problems/range-sum-query-immutable/","Grind 75"),
            ("VE","Left and Right Sum Differences","https://leetcode.com/problems/left-and-right-sum-differences/","NeetCode"),
            ("E","Subarray Sum Equals K","https://leetcode.com/problems/subarray-sum-equals-k/","Grokking"),
            ("E","Find Pivot Index","https://leetcode.com/problems/find-pivot-index/","NeetCode"),
            ("M","Product of Array Except Self","https://leetcode.com/problems/product-of-array-except-self/","NeetCode"),
            ("M","Contiguous Array","https://leetcode.com/problems/contiguous-array/","Grind 75"),
            ("M","Maximum Size Subarray Sum Equals k","https://leetcode.com/problems/maximum-size-subarray-sum-equals-k/","Love Babbar"),
            ("M","Subarray Sums Divisible by K","https://leetcode.com/problems/subarray-sums-divisible-by-k/","Striver"),
            ("M","Count Subarrays with Sum in Range","https://www.geeksforgeeks.org/number-subarrays-sum-less-k/","Striver"),
            ("H","Count of Range Sum","https://leetcode.com/problems/count-of-range-sum/","Grokking"),
        ]
    },
    "binary-search": {
        "emoji": "🔍", "name": "Binary Search",
        "hint": "When to use: sorted array, answer lies in a monotonic range, minimize/maximize over a range",
        "templates": "lo=0 hi=n-1, Binary search on answer (minimize/maximize)",
        "qs": [
            ("VE","Binary Search","https://leetcode.com/problems/binary-search/","NeetCode"),
            ("VE","Square Root Sqrt(x)","https://leetcode.com/problems/sqrtx/","Kunal K."),
            ("VE","Guess Number Higher or Lower","https://leetcode.com/problems/guess-number-higher-or-lower/","Kunal K."),
            ("VE","First Bad Version","https://leetcode.com/problems/first-bad-version/","Kunal K."),
            ("VE","Search Insert Position","https://leetcode.com/problems/search-insert-position/","Kunal K."),
            ("E","Valid Perfect Square","https://leetcode.com/problems/valid-perfect-square/","Kunal K."),
            ("E","Kth Missing Positive Number","https://leetcode.com/problems/kth-missing-positive-number/","Kunal K."),
            ("E","Peak Index in Mountain Array","https://leetcode.com/problems/peak-index-in-a-mountain-array/","Kunal K."),
            ("M","Search a 2D Matrix","https://leetcode.com/problems/search-a-2d-matrix/","NeetCode"),
            ("M","Koko Eating Bananas","https://leetcode.com/problems/koko-eating-bananas/","NeetCode"),
            ("M","Search in Rotated Sorted Array","https://leetcode.com/problems/search-in-rotated-sorted-array/","NeetCode"),
            ("M","Find Minimum in Rotated Sorted Array","https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/","NeetCode"),
            ("M","Find Peak Element","https://leetcode.com/problems/find-peak-element/","Kunal K."),
            ("M","Capacity to Ship Packages Within D Days","https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/","Striver"),
            ("H","Median of Two Sorted Arrays","https://leetcode.com/problems/median-of-two-sorted-arrays/","NeetCode"),
            ("H","Split Array Largest Sum","https://leetcode.com/problems/split-array-largest-sum/","Grokking"),
            ("H","Find in Mountain Array","https://leetcode.com/problems/find-in-mountain-array/","Kunal K."),
        ]
    },
}

import os

for folder, data in patterns.items():
    path = f"../questions/{folder}/questions.md"
    os.makedirs(os.path.dirname(path), exist_ok=True)

    diff_groups = {"VE": [], "E": [], "M": [], "H": []}
    for d, n, u, s in data["qs"]:
        diff_groups[d].append((n, u, s))

    diff_labels = {"VE": "🟢 Very Easy", "E": "🔵 Easy", "M": "🟡 Medium", "H": "🔴 Hard"}

    content = f"# {data['emoji']} {data['name']} — Questions\n\n"
    content += f"> **When to use:** {data['hint']}\n"
    content += f"> **Key templates:** {data['templates']}\n\n---\n\n"

    num = 1
    for diff in ["VE", "E", "M", "H"]:
        qs = diff_groups[diff]
        if not qs:
            continue
        content += f"## {diff_labels[diff]}\n"
        content += "| # | Problem | Platform | Source |\n|---|---------|----------|--------|\n"
        for n, u, s in qs:
            platform = "GFG" if "geeksforgeeks" in u else "LeetCode"
            content += f"| {num} | [{n}]({u}) | {platform} | {s} |\n"
            num += 1
        content += "\n"

    content += "---\n> 💡 Solve in order — Very Easy builds the pattern intuition for Hard.\n"

    with open(path, "w") as f:
        f.write(content)
    print(f"Created: {path}")

print("Done!")
