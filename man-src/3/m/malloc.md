---

title: "malloc(3)"
name: "malloc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-malloc/"
description: "malloc, free, calloc, realloc, reallocarray – allocate and free dynamic memory"
---

<p>malloc, free, calloc, realloc, reallocarray &#8211; allocate and free dynamic memory</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>,&#160;<i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
void *malloc(size_t size);
void free(void *_Nullable p);
void *calloc(size_t n, size_t size);
void *realloc(void *_Nullable p, size_t size);
void *reallocarray(void *_Nullable p, size_t n, size_t size);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>reallocarray():</p><pre><code>    Since glibc 2.29:
        _DEFAULT_SOURCE
    glibc 2.28 and earlier:
        _GNU_SOURCE</code></pre><h2>DESCRIPTION</h2> <h3>malloc()</h3>
<p>The <b>malloc</b>() function allocates <i>size</i> bytes and returns a pointer to the allocated memory. <i>The memory is not initialized</i>. If <i>size</i> is 0, then <b>malloc</b>() returns a unique pointer value that can later be successfully passed to <b>free</b>(). (See &quot;Nonportable behavior&quot; for portability issues.)</p> <h3>free()</h3>
<p>The <b>free</b>() function frees the memory space pointed to by <i>p</i>, which must have been returned by a previous call to <b>malloc</b>() or related functions. Otherwise, or if <i>p</i> has already been freed, undefined behavior occurs. If <i>p</i> is NULL, no operation is performed.</p> <h3>calloc()</h3>
<p>The <b>calloc</b>() function allocates memory for an array of <i>n</i> elements of <i>size</i> bytes each and returns a pointer to the allocated memory. The memory is set to zero. If <i>n</i> or <i>size</i> is 0, then <b>calloc</b>() returns a unique pointer value that can later be successfully passed to <b>free</b>().</p>
<p>If the multiplication of <i>n</i> and <i>size</i> would result in integer overflow, then <b>calloc</b>() returns an error. By contrast, an integer overflow would not be detected in the following call to <b>malloc</b>(), with the result that an incorrectly sized block of memory would be allocated:</p>

<pre>malloc(n * size);
</pre>

<h3>realloc()</h3>
<p>The <b>realloc</b>() function changes the size of the memory block pointed to by <i>p</i> to <i>size</i> bytes. The contents of the memory will be unchanged in the range from the start of the region up to the minimum of the old and new sizes. If the new size is larger than the old size, the added memory will <i>not</i> be initialized.</p>
<p>If <i>p</i> is NULL, then the call is equivalent to <i>malloc(size)</i>, for all values of <i>size</i>.</p>
<p>If <i>size</i> is equal to zero, and <i>p</i> is not NULL, then the call is equivalent to <i>free(p)</i> (but see &quot;Nonportable behavior&quot; for portability issues).</p>
<p>Unless <i>p</i> is NULL, it must have been returned by an earlier call to <b>malloc</b> or related functions. If the area pointed to was moved, a <i>free(p)</i> is done.</p> <h3>reallocarray()</h3>
<p>The <b>reallocarray</b>() function changes the size of (and possibly moves) the memory block pointed to by <i>p</i> to be large enough for an array of <i>n</i> elements, each of which is <i>size</i> bytes. It is equivalent to the call</p>

<pre>realloc(p, n * size);
</pre>
<p>However, unlike that <b>realloc</b>() call, <b>reallocarray</b>() fails safely in the case where the multiplication would overflow. If such an overflow occurs, <b>reallocarray</b>() returns an error.</p> <h2>RETURN VALUE</h2>
<p>The <b>malloc</b>(), <b>calloc</b>(), <b>realloc</b>(), and <b>reallocarray</b>() functions return a pointer to the allocated memory, which is suitably aligned for any type that fits into the requested size or less. On error, these functions return NULL and set <i>errno</i>. Attempting to allocate more than <b>PTRDIFF_MAX</b> bytes is considered an error, as an object that large could cause later pointer subtraction to overflow.</p>
<p>The <b>free</b>() function returns no value, and preserves <i>errno</i>.</p>
<p>The <b>realloc</b>() and <b>reallocarray</b>() functions return NULL if <i>p</i> is not NULL and the requested size is zero; this is not considered an error. (See &quot;Nonportable behavior&quot; for portability issues.) Otherwise, the returned pointer may be the same as <i>p</i> if the allocation was not moved (e.g., there was room to expand the allocation in-place), or different from <i>p</i> if the allocation was moved to a new address. If these functions fail, the original block is left untouched; it is not freed or moved.</p> <h2>ERRORS</h2>
<p><b>calloc</b>(), <b>malloc</b>(), <b>realloc</b>(), and <b>reallocarray</b>() can fail with the following error:</p>
<dl> <dt><b>ENOMEM</b></dt> <dd>Out of memory. Possibly, the application hit the <b>RLIMIT_AS</b> or <b>RLIMIT_DATA</b> limit described in <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2). Another reason could be that the number of mappings created by the caller process exceeded the limit specified by <i>/proc/sys/vm/max_map_count</i>.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>malloc (), free (), calloc (), realloc ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> <dt><b>malloc</b>()</dt> <dd></dd> <dt><b>free</b>()</dt> <dd></dd> <dt><b>calloc</b>()</dt> <dd></dd> <dt><b>realloc</b>()</dt> <dd>C23, POSIX.1-2024.</dd> <dt><b>reallocarray</b>()</dt> <dd>POSIX.1-2024.</dd>
</dl> <h3>realloc(p, 0)</h3>
<p>The behavior of <i>realloc(p,&#160;0)</i> in glibc doesn't conform to any of C99, C11, POSIX.1-2001, POSIX.1-2004, POSIX.1-2008, POSIX.1-2013, POSIX.1-2017, or POSIX.1-2024. The C17 specification was changed to make it conforming, but that specification made it impossible to write code that reliably determines if the input pointer is freed after <i>realloc(p,&#160;0)</i>, and C23 changed it again to make this undefined behavior, acknowledging that the C17 specification was broad enough, so that undefined behavior wasn't worse than that.</p>
<p><b>reallocarray</b>() suffers the same issues in glibc.</p>
<p>musl libc and the BSDs conform to all versions of ISO C and POSIX.1.</p>
<p>gnulib provides the <i>realloc-posix</i> module, which provides wrappers <b>realloc</b>() and <b>reallocarray</b>() that conform to all versions of ISO C and POSIX.1.</p>
<p>There's a proposal to standardize the BSD behavior: <a href="https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3621.txt">https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3621.txt</a>.</p> <h2>HISTORY</h2>
<dl> <dt><b>malloc</b>()</dt> <dd></dd> <dt><b>free</b>()</dt> <dd></dd> <dt><b>calloc</b>()</dt> <dd></dd> <dt><b>realloc</b>()</dt> <dd>POSIX.1-2001, C89.</dd> <dt><b>reallocarray</b>()</dt> <dd>glibc 2.26. OpenBSD 5.6, FreeBSD 11.0.</dd>
</dl>
<p><b>malloc</b>() and related functions rejected sizes greater than <b>PTRDIFF_MAX</b> starting in glibc 2.30.</p>
<p><b>free</b>() preserved <i>errno</i> starting in glibc 2.33.</p> <h3>realloc(p,&#160;0)</h3>
<p>C89 was ambiguous in its specification of <i>realloc(p,&#160;0)</i>. C99 partially fixed this.</p>
<p>The original implementation in glibc would have been conforming to C99. However, and ironically, trying to comply with C99 before the standard was released, glibc changed its behavior in glibc 2.1.1 into something that ended up not conforming to the final C99 specification (but this is debated, as the wording of the standard seems self-contradicting).</p> <h2>NOTES</h2>
<p>By default, Linux follows an optimistic memory allocation strategy. This means that when <b>malloc</b>() returns non-NULL there is no guarantee that the memory really is available. In case it turns out that the system is out of memory, one or more processes will be killed by the OOM killer. For more information, see the description of <i>/proc/sys/vm/overcommit_memory</i> and <i>/proc/sys/vm/oom_adj</i> in <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), and the Linux kernel source file <i>Documentation/vm/overcommit-accounting.rst</i>.</p>
<p>Normally, <b>malloc</b>() allocates memory from the heap, and adjusts the size of the heap as required, using <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2). When allocating blocks of memory larger than <b>MMAP_THRESHOLD</b> bytes, the glibc <b>malloc</b>() implementation allocates the memory as a private anonymous mapping using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2). <b>MMAP_THRESHOLD</b> is 128&#160;kB by default, but is adjustable using <b><a href="/docs/linux/man/3-mallopt/">mallopt</a></b>(3). Prior to Linux 4.7 allocations performed using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) were unaffected by the <b>RLIMIT_DATA</b> resource limit; since Linux 4.7, this limit is also enforced for allocations performed using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2).</p>
<p>To avoid corruption in multithreaded applications, mutexes are used internally to protect the memory-management data structures employed by these functions. In a multithreaded application in which threads simultaneously allocate and free memory, there could be contention for these mutexes. To scalably handle memory allocation in multithreaded applications, glibc creates additional <i>memory allocation arenas</i> if mutex contention is detected. Each arena is a large region of memory that is internally allocated by the system (using <b><a href="/docs/linux/man/2-brk/">brk</a></b>(2) or <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)), and managed with its own mutexes.</p>
<p>If your program uses a private memory allocator, it should do so by replacing <b>malloc</b>(), <b>free</b>(), <b>calloc</b>(), and <b>realloc</b>(). The replacement functions must implement the documented glibc behaviors, including <i>errno</i> handling, size-zero allocations, and overflow checking; otherwise, other library routines may crash or operate incorrectly. For example, if the replacement <i>free</i>() does not preserve <i>errno</i>, then seemingly unrelated library routines may fail without having a valid reason in <i>errno</i>. Private memory allocators may also need to replace other glibc functions; see &quot;Replacing malloc&quot; in the glibc manual for details.</p>
<p>Crashes in memory allocators are almost always related to heap corruption, such as overflowing an allocated chunk or freeing the same pointer twice.</p>
<p>The <b>malloc</b>() implementation is tunable via environment variables; see <b><a href="/docs/linux/man/3-mallopt/">mallopt</a></b>(3) for details.</p> <h3>Nonportable behavior</h3>
<p>The behavior of these functions when the requested size is zero is glibc specific; other implementations may return NULL without setting <i>errno</i>, and portable POSIX programs should tolerate such behavior. See <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3p).</p>
<p>POSIX requires memory allocators to set <i>errno</i> upon failure. However, the C standard does not require this, and applications portable to non-POSIX platforms should not assume this.</p>
<p>Portable programs should not use private memory allocators, as POSIX and the C standard do not allow replacement of <b>malloc</b>(), <b>free</b>(), <b>calloc</b>(), and <b>realloc</b>().</p> <h2>BUGS</h2>
<p>Programmers would naturally expect by induction that <i>realloc(p,&#160;size)</i> is consistent with <i>free(p)</i> and <i>malloc(size)</i>, as that is the behavior in the general case. This is not explicitly required by POSIX.1-2024 or C11, but all conforming implementations are consistent with that.</p>
<p>The glibc implementation of <b>realloc</b>() is not consistent with that, and as a consequence, it is dangerous to call <i>realloc(p,&#160;0)</i> in glibc.</p>
<p>A trivial workaround for glibc is calling it as <i>realloc(p,&#160;size?size:1)</i>.</p>
<p>The workaround for <b>reallocarray</b>() in glibc &#8212;which shares the same bug&#8212; would be <i>reallocarray(p,&#160;n?n:1,&#160;size?size:1)</i>.</p> <h2>EXAMPLES</h2>
<pre>#include &lt;err.h&gt;
#include &lt;stddef.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#define MALLOCARRAY(n, type)  ((type *) my_mallocarray(n, sizeof(type)))
#define MALLOC(type)          MALLOCARRAY(1, type)
static inline void *my_mallocarray(size_t n, size_t size);
int
main(void)
{
<br/>
    char  *p;
<br/>
    p = MALLOCARRAY(32, char);
<br/>
    if (p == NULL)
<br/>
        err(EXIT_FAILURE, &quot;malloc&quot;);
<br/>
    strlcpy(p, &quot;foo&quot;, 32);
<br/>
    puts(p);
}
static inline void *
my_mallocarray(size_t n, size_t size)
{
<br/>
    return reallocarray(NULL, n, size);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-valgrind/">valgrind</a></b>(1), <b><a href="/docs/linux/man/2-brk/">brk</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/3-alloca/">alloca</a></b>(3), <b><a href="/docs/linux/man/3-malloc_get_state/">malloc_get_state</a></b>(3), <b><a href="/docs/linux/man/3-malloc_info/">malloc_info</a></b>(3), <b><a href="/docs/linux/man/3-malloc_trim/">malloc_trim</a></b>(3), <b><a href="/docs/linux/man/3-malloc_usable_size/">malloc_usable_size</a></b>(3), <b><a href="/docs/linux/man/3-mallopt/">mallopt</a></b>(3), <b><a href="/docs/linux/man/3-mcheck/">mcheck</a></b>(3), <b><a href="/docs/linux/man/3-mtrace/">mtrace</a></b>(3), <b><a href="/docs/linux/man/3-posix_memalign/">posix_memalign</a></b>(3)</p>
<p>For details of the GNU C library implementation, see <a href="https://sourceware.org/glibc/wiki/MallocInternals">https://sourceware.org/glibc/wiki/MallocInternals</a>.</p>
