---
title: "djbsort_float64down(3)"
name: "djbsort_float64down"
section: "3"
letter: "d"
url: "/docs/linux/man/3-djbsort_float64down/"
description: "djbsort_float64down – Link with -ldjbsort."
---

<h3>NAME</h3>
<p>djbsort - sort array of integers or floating-point numbers</p> <h3>SYNOPSIS</h3>
<p>Using djbsort:</p>
<dl> 
 
<dd> <pre>#include &lt;djbsort.h&gt;
    </pre> </dd>
</dl>
<p>Link with -ldjbsort.</p>
<p>Sorting:</p>
<dl> 
 
<dd> <pre>int32_t x[n];
...
djbsort_int32(x,n);
djbsort_int32down(x,n);
uint32_t x[n];
...
djbsort_uint32(x,n);
djbsort_uint32down(x,n);
float x[n];
...
djbsort_float32(x,n);
djbsort_float32down(x,n);
int64_t x[n];
...
djbsort_int64(x,n);
djbsort_int64down(x,n);
uint64_t x[n];
...
djbsort_uint64(x,n);
djbsort_uint64down(x,n);
double x[n];
...
djbsort_float64(x,n);
djbsort_float64down(x,n);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>djbsort sorts an array x of n numeric elements, placing the sorted result in the same array. The down functions sort in reverse order.</p>
<p>The djbsort functions guarantee success: they sort in place, not allocating memory beyond a small amount of stack space.</p>
<p>Each function returns without doing anything if n is 1 or 0. The n type is a signed long long and thus can also be negative, in which case the function also returns without doing anything. (For any sorting library, a caller might sort all elements of a size-n array past the mth by sorting x+m,n-m; but what happens if n happens to be smaller than m and the caller does not check for this? Returning immediately on negative inputs is much more likely to be the desired behavior than crashing. Beware that this still does not deal with the problem of caller arithmetic overflowing if, e.g., m and n are size_t on a 32-bit machine.)</p>
<p>Each function guarantees that the outputs are exactly the inputs permuted into non-decreasing order, or non-increasing order for the down functions. Some sorting libraries do not provide this guarantee for floating-point arrays: they might replace some types of NaNs with other types of NaNs, or might even crash for floating-point inputs containing NaNs.</p>
<p>Other libraries include sorting functions that are typically slower than djbsort but that have the flexibility of being able to sort other data types: heapsort (in libc; sorts arbitrary types in place using a comparison callback); mergesort (in libbsd; sorts arbitrary types using a comparison callback; typically faster than heapsort but does not sort in place); qsort (in libc; sorts arbitrary types in place using a comparison callback; typically faster than mergesort but much slower for some inputs); radixsort (in libbsd; sorts pointers to strings in place); std::sort (in the C++ standard library; sorts arbitrary comparable types using templates).</p> <h3>SEE ALSO</h3>
<p><b>djbsort-fulltest</b>(1), <b>djbsort-speed</b>(1), <b>djbsort-test</b>(1), <b><a href="/docs/linux/man/3-heapsort/">heapsort</a></b>(3), <b><a href="/docs/linux/man/3-mergesort/">mergesort</a></b>(3), <b><a href="/docs/linux/man/3-qsort/">qsort</a></b>(3), <b><a href="/docs/linux/man/3-radixsort/">radixsort</a></b>(3)</p>
