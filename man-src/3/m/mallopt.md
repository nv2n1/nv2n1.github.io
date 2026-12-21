---

title: "mallopt(3)"
name: "mallopt"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mallopt/"
description: "mallopt – set memory allocation parameters"
---

<p>mallopt – set memory allocation parameters</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;malloc.h&gt;
int mallopt(int param, int value);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mallopt</b>() function adjusts parameters that control the behavior of the memory-allocation functions (see <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)). The <i>param</i> argument specifies the parameter to be modified, and <i>value</i> specifies the new value for that parameter.</p>
<p>The following values can be specified for <i>param</i>:</p>
<dl> 
<dt><b>M_ARENA_MAX</b></dt> 
<dd>If this parameter has a nonzero value, it defines a hard limit on the maximum number of arenas that can be created. An arena represents a pool of memory that can be used by <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) (and similar) calls to service allocation requests. Arenas are thread safe and therefore may have multiple concurrent memory requests. The trade-off is between the number of threads and the number of arenas. The more arenas you have, the lower the per-thread contention, but the higher the memory usage.</dd>
<dd>The default value of this parameter is 0, meaning that the limit on the number of arenas is determined according to the setting of <b>M_ARENA_TEST</b>.</dd> 
 
<dd>This parameter has been available since glibc 2.10 via <b>--enable-experimental-malloc</b>, and since glibc 2.15 by default. In some versions of the allocator there was no limit on the number of created arenas (e.g., CentOS 5, RHEL 5).</dd> 
 
<dd>When employing newer glibc versions, applications may in some cases exhibit high contention when accessing arenas. In these cases, it may be beneficial to increase <b>M_ARENA_MAX</b> to match the number of threads. This is similar in behavior to strategies taken by tcmalloc and jemalloc (e.g., per-thread allocation pools).</dd></dl>
<dl> 
<dt><b>M_ARENA_TEST</b></dt> 
<dd>This parameter specifies a value, in number of arenas created, at which point the system configuration will be examined to determine a hard limit on the number of created arenas. (See <b>M_ARENA_MAX</b> for the definition of an arena.)</dd>
<dd>The computation of the arena hard limit is implementation-defined and is usually calculated as a multiple of the number of available CPUs. Once the hard limit is computed, the result is final and constrains the total number of arenas.</dd> 
 
<dd>The default value for the <b>M_ARENA_TEST</b> parameter is 2 on systems where <i>sizeof(long)</i> is 4; otherwise the default value is 8.</dd> 
 
<dd>This parameter has been available since glibc 2.10 via <b>--enable-experimental-malloc</b>, and since glibc 2.15 by default.</dd> 
 
<dd>The value of <b>M_ARENA_TEST</b> is not used when <b>M_ARENA_MAX</b> has a nonzero value.</dd></dl>
<dl> 
<dt><b>M_CHECK_ACTION</b></dt> 
<dd>Setting this parameter controls how glibc responds when various kinds of programming errors are detected (e.g., freeing the same pointer twice). The 3 least significant bits (2, 1, and 0) of the value assigned to this parameter determine the glibc behavior, as follows:</dd>
</dl> <dl> 
<dt>Bit 0</dt> 
<dd>If this bit is set, then print a one-line message on <i>stderr</i> that provides details about the error. The message starts with the string &quot;*** glibc detected ***&quot;, followed by the program name, the name of the memory-allocation function in which the error was detected, a brief description of the error, and the memory address where the error was detected.</dd> 
<dt>Bit 1</dt> 
<dd>If this bit is set, then, after printing any error message specified by bit 0, the program is terminated by calling <b><a href="/docs/linux/man/3-abort/">abort</a></b>(3). Since glibc 2.4, if bit 0 is also set, then, between printing the error message and aborting, the program also prints a stack trace in the manner of <b><a href="/docs/linux/man/3-backtrace/">backtrace</a></b>(3), and prints the process's memory mapping in the style of <i>/proc/</i>pid<i>/maps</i> (see <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)).</dd> 
<dt>Bit 2 (since glibc 2.4)</dt> 
<dd>This bit has an effect only if bit 0 is also set. If this bit is set, then the one-line message describing the error is simplified to contain just the name of the function where the error was detected and the brief description of the error.</dd>
<dd>The remaining bits in <i>value</i> are ignored.</dd> 
 
<dd>Combining the above details, the following numeric values are meaningful for <b>M_CHECK_ACTION</b>:</dd></dl> <dl> 
<dt><b>0</b></dt> 
<dd>Ignore error conditions; continue execution (with undefined results).</dd> 
<dt><b>1</b></dt> 
<dd>Print a detailed error message and continue execution.</dd> 
<dt><b>2</b></dt> 
<dd>Abort the program.</dd> 
<dt><b>3</b></dt> 
<dd>Print detailed error message, stack trace, and memory mappings, and abort the program.</dd> 
<dt><b>5</b></dt> 
<dd>Print a simple error message and continue execution.</dd> 
<dt><b>7</b></dt> 
<dd>Print simple error message, stack trace, and memory mappings, and abort the program.</dd>
<dd>Since glibc 2.3.4, the default value for the <b>M_CHECK_ACTION</b> parameter is 3. In glibc 2.3.3 and earlier, the default value is 1.</dd> 
 
<dd>Using a nonzero <b>M_CHECK_ACTION</b> value can be useful because otherwise a crash may happen much later, and the true cause of the problem is then very hard to track down.</dd></dl>
<dl> 
<dt><b>M_MMAP_MAX</b></dt> 
<dd>This parameter specifies the maximum number of allocation requests that may be simultaneously serviced using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2). This parameter exists because some systems have a limited number of internal tables for use by <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), and using more than a few of them may degrade performance.</dd>
<dd>The default value is 65,536, a value which has no special significance and which serves only as a safeguard. Setting this parameter to 0 disables the use of <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) for servicing large allocation requests.</dd></dl>
<dl> 
<dt><b>M_MMAP_THRESHOLD</b></dt> 
<dd>For allocations greater than or equal to the limit specified (in bytes) by <b>M_MMAP_THRESHOLD</b> that can't be satisfied from the free list, the memory-allocation functions employ <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) instead of increasing the program break using <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2).</dd>
<dd>Allocating memory using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) has the significant advantage that the allocated memory blocks can always be independently released back to the system. (By contrast, the heap can be trimmed only if memory is freed at the top end.) On the other hand, there are some disadvantages to the use of <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2): deallocated space is not placed on the free list for reuse by later allocations; memory may be wasted because <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) allocations must be page-aligned; and the kernel must perform the expensive task of zeroing out memory allocated via <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2). Balancing these factors leads to a default setting of 128*1024 for the <b>M_MMAP_THRESHOLD</b> parameter.</dd> 
 
<dd>The lower limit for this parameter is 0. The upper limit is <b>DEFAULT_MMAP_THRESHOLD_MAX</b>: 512*1024 on 32-bit systems or <i>4*1024*1024*sizeof(long)</i> on 64-bit systems.</dd> 
 
<dd><i>Note</i>: Nowadays, glibc uses a dynamic mmap threshold by default. The initial value of the threshold is 128*1024, but when blocks larger than the current threshold and less than or equal to <b>DEFAULT_MMAP_THRESHOLD_MAX</b> are freed, the threshold is adjusted upward to the size of the freed block. When dynamic mmap thresholding is in effect, the threshold for trimming the heap is also dynamically adjusted to be twice the dynamic mmap threshold. Dynamic adjustment of the mmap threshold is disabled if any of the <b>M_TRIM_THRESHOLD</b>, <b>M_TOP_PAD</b>, <b>M_MMAP_THRESHOLD</b>, or <b>M_MMAP_MAX</b> parameters is set.</dd></dl>
<dl> 
<dt><b>M_MXFAST</b> (since glibc 2.3)</dt> 
<dd>Set the upper limit for memory allocation requests that are satisfied using &quot;fastbins&quot;. (The measurement unit for this parameter is bytes.) Fastbins are storage areas that hold deallocated blocks of memory of the same size without merging adjacent free blocks. Subsequent reallocation of blocks of the same size can be handled very quickly by allocating from the fastbin, although memory fragmentation and the overall memory footprint of the program can increase.</dd>
<dd>The default value for this parameter is <i>64*sizeof(size_t)/4</i> (i.e., 64 on 32-bit architectures). The range for this parameter is 0 to <i>80*sizeof(size_t)/4</i>. Setting <b>M_MXFAST</b> to 0 disables the use of fastbins.</dd></dl>
<dl> 
<dt><b>M_PERTURB</b> (since glibc 2.4)</dt> 
<dd>If this parameter is set to a nonzero value, then bytes of allocated memory (other than allocations via <b><a href="/docs/linux/man/3-calloc/">calloc</a></b>(3)) are initialized to the complement of the value in the least significant byte of <i>value</i>, and when allocated memory is released using <b><a href="/docs/linux/man/3-free/">free</a></b>(3), the freed bytes are set to the least significant byte of <i>value</i>. This can be useful for detecting errors where programs incorrectly rely on allocated memory being initialized to zero, or reuse values in memory that has already been freed.</dd>
<dd>The default value for this parameter is 0.</dd></dl>
<dl> 
<dt><b>M_TOP_PAD</b></dt> 
<dd>This parameter defines the amount of padding to employ when calling <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2) to modify the program break. (The measurement unit for this parameter is bytes.) This parameter has an effect in the following circumstances:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>When the program break is increased, then <b>M_TOP_PAD</b> bytes are added to the <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2) request.</dd> 
<dt>•</dt> 
<dd>When the heap is trimmed as a consequence of calling <b><a href="/docs/linux/man/3-free/">free</a></b>(3) (see the discussion of <b>M_TRIM_THRESHOLD</b>) this much free space is preserved at the top of the heap.</dd>
<dd>In either case, the amount of padding is always rounded to a system page boundary.</dd> 
 
<dd>Modifying <b>M_TOP_PAD</b> is a trade-off between increasing the number of system calls (when the parameter is set low) and wasting unused memory at the top of the heap (when the parameter is set high).</dd> 
 
<dd>The default value for this parameter is 128*1024.</dd></dl>
<dl> 
<dt><b>M_TRIM_THRESHOLD</b></dt> 
<dd>When the amount of contiguous free memory at the top of the heap grows sufficiently large, <b><a href="/docs/linux/man/3-free/">free</a></b>(3) employs <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2) to release this memory back to the system. (This can be useful in programs that continue to execute for a long period after freeing a significant amount of memory.) The <b>M_TRIM_THRESHOLD</b> parameter specifies the minimum size (in bytes) that this block of memory must reach before <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2) is used to trim the heap.</dd>
<dd>The default value for this parameter is 128*1024. Setting <b>M_TRIM_THRESHOLD</b> to -1 disables trimming completely.</dd> 
 
<dd>Modifying <b>M_TRIM_THRESHOLD</b> is a trade-off between increasing the number of system calls (when the parameter is set low) and wasting unused memory at the top of the heap (when the parameter is set high).</dd></dl> <h3>Environment variables</h3>
<p>A number of environment variables can be defined to modify some of the same parameters as are controlled by <b>mallopt</b>(). Using these variables has the advantage that the source code of the program need not be changed. To be effective, these variables must be defined before the first call to a memory-allocation function. (If the same parameters are adjusted via <b>mallopt</b>(), then the <b>mallopt</b>() settings take precedence.) For security reasons, these variables are ignored in set-user-ID and set-group-ID programs.</p>
<p>The environment variables are as follows (note the trailing underscore at the end of the name of some variables):</p>
<dl> 
<dt><b>MALLOC_ARENA_MAX</b></dt> 
<dd>Controls the same parameter as <b>mallopt</b>() <b>M_ARENA_MAX</b>.</dd> 
<dt><b>MALLOC_ARENA_TEST</b></dt> 
<dd>Controls the same parameter as <b>mallopt</b>() <b>M_ARENA_TEST</b>.</dd> 
<dt><b>MALLOC_CHECK_</b></dt> 
<dd>This environment variable controls the same parameter as <b>mallopt</b>() <b>M_CHECK_ACTION</b>. If this variable is set to a nonzero value, then a special implementation of the memory-allocation functions is used. (This is accomplished using the <b><a href="/docs/linux/man/3-malloc_hook/">malloc_hook</a></b>(3) feature.) This implementation performs additional error checking, but is slower than the standard set of memory-allocation functions. (This implementation does not detect all possible errors; memory leaks can still occur.)</dd>
<dd>The value assigned to this environment variable should be a single digit, whose meaning is as described for <b>M_CHECK_ACTION</b>. Any characters beyond the initial digit are ignored.</dd> 
 
<dd>For security reasons, the effect of <b>MALLOC_CHECK_</b> is disabled by default for set-user-ID and set-group-ID programs. However, if the file <i>/etc/suid-debug</i> exists (the content of the file is irrelevant), then <b>MALLOC_CHECK_</b> also has an effect for set-user-ID and set-group-ID programs.</dd></dl>
<dl> 
<dt><b>MALLOC_MMAP_MAX_</b></dt> 
<dd>Controls the same parameter as <b>mallopt</b>() <b>M_MMAP_MAX</b>.</dd> 
<dt><b>MALLOC_MMAP_THRESHOLD_</b></dt> 
<dd>Controls the same parameter as <b>mallopt</b>() <b>M_MMAP_THRESHOLD</b>.</dd> 
<dt><b>MALLOC_PERTURB_</b></dt> 
<dd>Controls the same parameter as <b>mallopt</b>() <b>M_PERTURB</b>.</dd> 
<dt><b>MALLOC_TRIM_THRESHOLD_</b></dt> 
<dd>Controls the same parameter as <b>mallopt</b>() <b>M_TRIM_THRESHOLD</b>.</dd> 
<dt><b>MALLOC_TOP_PAD_</b></dt> 
<dd>Controls the same parameter as <b>mallopt</b>() <b>M_TOP_PAD</b>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>mallopt</b>() returns 1. On error, it returns 0.</p> <h2>ERRORS</h2>
<p>On error, <i>errno</i> is <i>not</i> set.</p> <h2>VERSIONS</h2>
<p>A similar function exists on many System V derivatives, but the range of values for <i>param</i> varies across systems. The SVID defined options <b>M_MXFAST</b>, <b>M_NLBLKS</b>, <b>M_GRAIN</b>, and <b>M_KEEP</b>, but only the first of these is implemented in glibc.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>glibc 2.0.</p> <h2>BUGS</h2>
<p>Specifying an invalid value for <i>param</i> does not generate an error.</p>
<p>A calculation error within the glibc implementation means that a call of the form:</p>

<pre>mallopt(M_MXFAST, n)
</pre><p>does not result in fastbins being employed for all allocations of size up to <i>n</i>. To ensure desired results, <i>n</i> should be rounded up to the next multiple greater than or equal to <i>(2k+1)*sizeof(size_t)</i>, where <i>k</i> is an integer.</p>
<p>If <b>mallopt</b>() is used to set <b>M_PERTURB</b>, then, as expected, the bytes of allocated memory are initialized to the complement of the byte in <i>value</i>, and when that memory is freed, the bytes of the region are initialized to the byte specified in <i>value</i>. However, there is an off-by-<i>sizeof(size_t)</i> error in the implementation: instead of initializing precisely the block of memory being freed by the call <i>free(p)</i>, the block starting at <i>p+sizeof(size_t)</i> is initialized.</p> <h2>EXAMPLES</h2>
<p>The program below demonstrates the use of <b>M_CHECK_ACTION</b>. If the program is supplied with an (integer) command-line argument, then that argument is used to set the <b>M_CHECK_ACTION</b> parameter. The program then allocates a block of memory, and frees it twice (an error).</p>
<p>The following shell session shows what happens when we run this program under glibc, with the default value for <b>M_CHECK_ACTION</b>:</p>

<pre>$<b> ./a.out</b>;
main(): returned from first free() call
*** glibc detected *** ./a.out: double free or corruption (top): 0x09d30008 ***
======= Backtrace: =========
/lib/libc.so.6(+0x6c501)[0x523501]
/lib/libc.so.6(+0x6dd70)[0x524d70]
/lib/libc.so.6(cfree+0x6d)[0x527e5d]
./a.out[0x80485db]
/lib/libc.so.6(__libc_start_main+0xe7)[0x4cdce7]
./a.out[0x8048471]
======= Memory map: ========
001e4000-001fe000 r-xp 00000000 08:06 1083555    /lib/libgcc_s.so.1
001fe000-001ff000 r--p 00019000 08:06 1083555    /lib/libgcc_s.so.1
[some lines omitted]
b7814000-b7817000 rw-p 00000000 00:00 0
bff53000-bff74000 rw-p 00000000 00:00 0          [stack]
Aborted (core dumped)
</pre><p>The following runs show the results when employing other values for <b>M_CHECK_ACTION</b>:</p>

<pre>$<b> ./a.out 1</b>;             # Diagnose error and continue
main(): returned from first free() call
*** glibc detected *** ./a.out: double free or corruption (top): 0x09cbe008 ***
main(): returned from second free() call
$<b> ./a.out 2</b>;             # Abort without error message
main(): returned from first free() call
Aborted (core dumped)
$<b> ./a.out 0</b>;             # Ignore error and continue
main(): returned from first free() call
main(): returned from second free() call
</pre><p>The next run shows how to set the same parameter using the <b>MALLOC_CHECK_</b> environment variable:</p>

<pre>$<b> MALLOC_CHECK_=1 ./a.out</b>;
main(): returned from first free() call
*** glibc detected *** ./a.out: free(): invalid pointer: 0x092c2008 ***
main(): returned from second free() call
</pre><h3>Program source</h3>

<pre>#include &lt;malloc.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
    char *p;
    if (argc &gt; 1) {
        if (mallopt(M_CHECK_ACTION, atoi(argv[1])) != 1) {
            fprintf(stderr, &quot;mallopt() failed&quot;);
            exit(EXIT_FAILURE);
        }
    }
    p = malloc(1000);
    if (p == NULL) {
        fprintf(stderr, &quot;malloc() failed&quot;);
        exit(EXIT_FAILURE);
    }
    free(p);
    printf(&quot;%s(): returned from first free() call\n&quot;, __func__);
    free(p);
    printf(&quot;%s(): returned from second free() call\n&quot;, __func__);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2), <b><a href="/docs/linux/man/3-mallinfo/">mallinfo</a></b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-malloc_hook/">malloc_hook</a></b>(3), <b><a href="/docs/linux/man/3-malloc_info/">malloc_info</a></b>(3), <b><a href="/docs/linux/man/3-malloc_stats/">malloc_stats</a></b>(3), <b><a href="/docs/linux/man/3-malloc_trim/">malloc_trim</a></b>(3), <b><a href="/docs/linux/man/3-mcheck/">mcheck</a></b>(3), <b><a href="/docs/linux/man/3-mtrace/">mtrace</a></b>(3), <b><a href="/docs/linux/man/3-posix_memalign/">posix_memalign</a></b>(3)</p>
