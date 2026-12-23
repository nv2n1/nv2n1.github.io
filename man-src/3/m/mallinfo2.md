---
title: "mallinfo2(3)"
name: "mallinfo2"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mallinfo2/"
description: "mallinfo, mallinfo2 – obtain memory allocation information"
---

<p>mallinfo, mallinfo2 – obtain memory allocation information</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;malloc.h&gt;
struct mallinfo mallinfo(void);
struct mallinfo2 mallinfo2(void);</code></pre><h2>DESCRIPTION</h2>
<p>These functions return a copy of a structure containing information about memory allocations performed by <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) and related functions. The structure returned by each function contains the same fields. However, the older function, <b>mallinfo</b>(), is deprecated since the type used for the fields is too small (see BUGS).</p>
<p>Note that not all allocations are visible to these functions; see BUGS and consider using <b><a href="/docs/linux/man/3-malloc_info/">malloc_info</a></b>(3) instead.</p>
<p>The <i>mallinfo2</i> structure returned by <b>mallinfo2</b>() is defined as follows:</p>

<pre>struct mallinfo2 {
    size_t arena;     /* Non-mmapped space allocated (bytes) */
    size_t ordblks;   /* Number of free chunks */
    size_t smblks;    /* Number of free fastbin blocks */
    size_t hblks;     /* Number of mmapped regions */
    size_t hblkhd;    /* Space allocated in mmapped regions
                         (bytes) */
    size_t usmblks;   /* See below */
    size_t fsmblks;   /* Space in freed fastbin blocks (bytes) */
    size_t uordblks;  /* Total allocated space (bytes) */
    size_t fordblks;  /* Total free space (bytes) */
    size_t keepcost;  /* Top-most, releasable space (bytes) */
};
</pre><p>The <i>mallinfo</i> structure returned by the deprecated <b>mallinfo</b>() function is exactly the same, except that the fields are typed as <i>int</i>.</p>
<p>The structure fields contain the following information:</p>
<dl> 
<dt><i>arena</i></dt> 
<dd>The total amount of memory allocated by means other than <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) (i.e., memory allocated on the heap). This figure includes both in-use blocks and blocks on the free list.</dd> 
<dt><i>ordblks</i></dt> 
<dd>The number of ordinary (i.e., non-fastbin) free blocks.</dd> 
<dt><i>smblks</i></dt> 
<dd>The number of fastbin free blocks (see <b><a href="/docs/linux/man/3-mallopt/">mallopt</a></b>(3)).</dd> 
<dt><i>hblks</i></dt> 
<dd>The number of blocks currently allocated using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2). (See the discussion of <b>M_MMAP_THRESHOLD</b> in <b><a href="/docs/linux/man/3-mallopt/">mallopt</a></b>(3).)</dd> 
<dt><i>hblkhd</i></dt> 
<dd>The number of bytes in blocks currently allocated using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2).</dd> 
<dt><i>usmblks</i></dt> 
<dd>This field is unused, and is always 0. Historically, it was the &quot;highwater mark&quot; for allocated space—that is, the maximum amount of space that was ever allocated (in bytes); this field was maintained only in nonthreading environments.</dd> 
<dt><i>fsmblks</i></dt> 
<dd>The total number of bytes in fastbin free blocks.</dd> 
<dt><i>uordblks</i></dt> 
<dd>The total number of bytes used by in-use allocations.</dd> 
<dt><i>fordblks</i></dt> 
<dd>The total number of bytes in free blocks.</dd> 
<dt><i>keepcost</i></dt> 
<dd>The total amount of releasable free space at the top of the heap. This is the maximum number of bytes that could ideally (i.e., ignoring page alignment restrictions, and so on) be released by <b><a href="/docs/linux/man/3-malloc_trim/">malloc_trim</a></b>(3).</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mallinfo (), mallinfo2 ()</td> <td>Thread safety</td> <td>MT-Unsafe init const:mallopt</td> </tr>
</table>
<p><b>mallinfo</b>()/ <b>mallinfo2</b>() would access some global internal objects. If modify them with non-atomically, may get inconsistent results. The identifier <i>mallopt</i> in <i>const:mallopt</i> mean that <b>mallopt</b>() would modify the global internal objects with atomics, that make sure <b>mallinfo</b>()/ <b>mallinfo2</b>() is safe enough, others modify with non-atomically maybe not.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>mallinfo</b>()</dt> 
<dd>glibc 2.0. SVID.</dd> 
<dt><b>mallinfo2</b>()</dt> 
<dd>glibc 2.33.</dd>
</dl> <h2>BUGS</h2>
<p><b>Information is returned for only the main memory allocation area.</b> Allocations in other arenas are excluded. See <b><a href="/docs/linux/man/3-malloc_stats/">malloc_stats</a></b>(3) and <b><a href="/docs/linux/man/3-malloc_info/">malloc_info</a></b>(3) for alternatives that include information about other arenas.</p>
<p>The fields of the <i>mallinfo</i> structure that is returned by the older <b>mallinfo</b>() function are typed as <i>int</i>. However, because some internal bookkeeping values may be of type <i>long</i>, the reported values may wrap around zero and thus be inaccurate.</p> <h2>EXAMPLES</h2>
<p>The program below employs <b>mallinfo2</b>() to retrieve memory allocation statistics before and after allocating and freeing some blocks of memory. The statistics are displayed on standard output.</p>
<p>The first two command-line arguments specify the number and size of blocks to be allocated with <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3).</p>
<p>The remaining three arguments specify which of the allocated blocks should be freed with <b><a href="/docs/linux/man/3-free/">free</a></b>(3). These three arguments are optional, and specify (in order): the step size to be used in the loop that frees blocks (the default is 1, meaning free all blocks in the range); the ordinal position of the first block to be freed (default 0, meaning the first allocated block); and a number one greater than the ordinal position of the last block to be freed (default is one greater than the maximum block number). If these three arguments are omitted, then the defaults cause all allocated blocks to be freed.</p>
<p>In the following example run of the program, 1000 allocations of 100 bytes are performed, and then every second allocated block is freed:</p>

<pre>$<b> ./a.out 1000 100 2</b>;
============== Before allocating blocks ==============
Total non-mmapped bytes (arena):       0
# of free chunks (ordblks):            1
# of free fastbin blocks (smblks):     0
# of mapped regions (hblks):           0
Bytes in mapped regions (hblkhd):      0
Max. total allocated space (usmblks):  0
Free bytes held in fastbins (fsmblks): 0
Total allocated space (uordblks):      0
Total free space (fordblks):           0
Topmost releasable block (keepcost):   0
============== After allocating blocks ==============
Total non-mmapped bytes (arena):       135168
# of free chunks (ordblks):            1
# of free fastbin blocks (smblks):     0
# of mapped regions (hblks):           0
Bytes in mapped regions (hblkhd):      0
Max. total allocated space (usmblks):  0
Free bytes held in fastbins (fsmblks): 0
Total allocated space (uordblks):      104000
Total free space (fordblks):           31168
Topmost releasable block (keepcost):   31168
============== After freeing blocks ==============
Total non-mmapped bytes (arena):       135168
# of free chunks (ordblks):            501
# of free fastbin blocks (smblks):     0
# of mapped regions (hblks):           0
Bytes in mapped regions (hblkhd):      0
Max. total allocated space (usmblks):  0
Free bytes held in fastbins (fsmblks): 0
Total allocated space (uordblks):      52000
Total free space (fordblks):           83168
Topmost releasable block (keepcost):   31168
</pre><h3>Program source</h3>

<pre>#include &lt;malloc.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#define streq(...)  (strcmp(__VA_ARGS__) == 0)
static void
display_mallinfo2(void)
{
    struct mallinfo2 mi;
    mi = mallinfo2();
    printf(&quot;Total non-mmapped bytes (arena):       %zu\n&quot;, mi.arena);
    printf(&quot;# of free chunks (ordblks):            %zu\n&quot;, mi.ordblks);
    printf(&quot;# of free fastbin blocks (smblks):     %zu\n&quot;, mi.smblks);
    printf(&quot;# of mapped regions (hblks):           %zu\n&quot;, mi.hblks);
    printf(&quot;Bytes in mapped regions (hblkhd):      %zu\n&quot;, mi.hblkhd);
    printf(&quot;Max. total allocated space (usmblks):  %zu\n&quot;, mi.usmblks);
    printf(&quot;Free bytes held in fastbins (fsmblks): %zu\n&quot;, mi.fsmblks);
    printf(&quot;Total allocated space (uordblks):      %zu\n&quot;, mi.uordblks);
    printf(&quot;Total free space (fordblks):           %zu\n&quot;, mi.fordblks);
    printf(&quot;Topmost releasable block (keepcost):   %zu\n&quot;, mi.keepcost);
}
int
main(int argc, char *argv[])
{
#define MAX_ALLOCS 500000
    char *alloc[MAX_ALLOCS];
    size_t blockSize, numBlocks, freeBegin, freeEnd, freeStep;
    if (argc &lt; 3 || streq(argv[1], &quot;--help&quot;)) {
        fprintf(stderr, &quot;%s num-blocks block-size [free-step &quot;
                &quot;[start-free [end-free]]]\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    numBlocks = atoi(argv[1]);
    blockSize = atoi(argv[2]);
    freeStep = (argc &gt; 3) ? atoi(argv[3]) : 1;
    freeBegin = (argc &gt; 4) ? atoi(argv[4]) : 0;
    freeEnd = (argc &gt; 5) ? atoi(argv[5]) : numBlocks;
    printf(&quot;============== Before allocating blocks ==============\n&quot;);
    display_mallinfo2();
    for (size_t j = 0; j &lt; numBlocks; j++) {
        if (numBlocks &gt;= MAX_ALLOCS) {
            fprintf(stderr, &quot;Too many allocations\n&quot;);
            exit(EXIT_FAILURE);
        }
        alloc[j] = malloc(blockSize);
        if (alloc[j] == NULL) {
            perror(&quot;malloc&quot;);
            exit(EXIT_FAILURE);
        }
    }
    printf(&quot;\n============== After allocating blocks ==============\n&quot;);
    display_mallinfo2();
    for (size_t j = freeBegin; j &lt; freeEnd; j += freeStep)
        free(alloc[j]);
    printf(&quot;\n============== After freeing blocks ==============\n&quot;);
    display_mallinfo2();
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-malloc_info/">malloc_info</a></b>(3), <b><a href="/docs/linux/man/3-malloc_stats/">malloc_stats</a></b>(3), <b><a href="/docs/linux/man/3-malloc_trim/">malloc_trim</a></b>(3), <b><a href="/docs/linux/man/3-mallopt/">mallopt</a></b>(3)</p>
