---
title: "rte_bitmap(3)"
name: "rte_bitmap"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bitmap/"
description: "rte_bitmap"
---

<p>rte_bitmap</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_bitmap.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t * array1 uint64_t * array2 uint32_t array1_size uint32_t array2_size uint32_t index1 uint32_t offset1 uint32_t index2 uint32_t go2</p><h2>Detailed Description</h2>
<p>Bitmap data structure</p>
<p>Definition at line <b>61</b> of file <b>rte_bitmap.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t* array1</h3>
<p>Bitmap array1</p>
<p>Definition at line <b>63</b> of file <b>rte_bitmap.h</b>.</p> <h3>uint64_t* array2</h3>
<p>Bitmap array2</p>
<p>Definition at line <b>64</b> of file <b>rte_bitmap.h</b>.</p> <h3>uint32_t array1_size</h3>
<p>Number of 64-bit slabs in array1 that are actually used</p>
<p>Definition at line <b>65</b> of file <b>rte_bitmap.h</b>.</p> <h3>uint32_t array2_size</h3>
<p>Number of 64-bit slabs in array2</p>
<p>Definition at line <b>66</b> of file <b>rte_bitmap.h</b>.</p> <h3>uint32_t index1</h3>
<p>Bitmap scan: Index of current array1 slab</p>
<p>Definition at line <b>69</b> of file <b>rte_bitmap.h</b>.</p> <h3>uint32_t offset1</h3>
<p>Bitmap scan: Offset of current bit within current array1 slab</p>
<p>Definition at line <b>70</b> of file <b>rte_bitmap.h</b>.</p> <h3>uint32_t index2</h3>
<p>Bitmap scan: Index of current array2 slab</p>
<p>Definition at line <b>71</b> of file <b>rte_bitmap.h</b>.</p> <h3>uint32_t go2</h3>
<p>Bitmap scan: Go/stop condition for current array2 cache line</p>
<p>Definition at line <b>72</b> of file <b>rte_bitmap.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
