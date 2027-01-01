---

title: "jemalloc(3)"
name: "jemalloc"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jemalloc/"
description: "jemalloc – general purpose memory allocation functions"
---

<p>jemalloc – general purpose memory allocation functions</p> <h2>LIBRARY</h2>
<p>This manual describes jemalloc 5.3.1-0-g81034ce1f1373e37dc865038e1bc8eeecf559ce8. More information can be found at the <b>jemalloc website</b>[1].</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;jemalloc/jemalloc.h&gt;</code></pre><h3>Standard API</h3><pre><code>void *malloc(size_t size);
void *calloc(size_t number, size_t size);
int posix_memalign(void **ptr, size_t alignment, size_t size);
void *aligned_alloc(size_t alignment, size_t size);
void *realloc(void *ptr, size_t size);
void free(void *ptr);
void free_sized(void *ptr, size_t size);
void free_aligned_sized(void *ptr, size_t alignment, size_t size);</code></pre><h3>Non-standard API</h3><pre><code>void *mallocx(size_t size, int flags);
void *rallocx(void *ptr, size_t size, int flags);
size_t xallocx(void *ptr, size_t size, size_t extra, int flags);
size_t sallocx(void *ptr, int flags);
void dallocx(void *ptr, int flags);
void sdallocx(void *ptr, size_t size, int flags);
size_t nallocx(size_t size, int flags);
int mallctl(const char *name, void *oldp, size_t *oldlenp, void *newp, size_t newlen);
int mallctlnametomib(const char *name, size_t *mibp, size_t *miblenp);
int mallctlbymib(const size_t *mib, size_t miblen, void *oldp, size_t *oldlenp, void *newp, size_t newlen);
void malloc_stats_print(void (*write_cb) (void *, const char *), void *cbopaque, const char *opts);
size_t malloc_usable_size(const void *ptr);
void (*malloc_message)(void *cbopaque, const char *s);
const char *malloc_conf;</code></pre><h2>DESCRIPTION</h2> <h3>Standard API</h3>
<p>The malloc() function allocates <i>size</i> bytes of uninitialized memory. The allocated space is suitably aligned (after possible pointer coercion) for storage of any type of object.</p>
<p>The calloc() function allocates space for <i>number</i> objects, each <i>size</i> bytes in length. The result is identical to calling malloc() with an argument of <i>number</i> * <i>size</i>, with the exception that the allocated memory is explicitly initialized to zero bytes.</p>
<p>The posix_memalign() function allocates <i>size</i> bytes of memory such that the allocation's base address is a multiple of <i>alignment</i>, and returns the allocation in the value pointed to by <i>ptr</i>. The requested <i>alignment</i> must be a power of 2 at least as large as sizeof(<b>void *</b>).</p>
<p>The aligned_alloc() function allocates <i>size</i> bytes of memory such that the allocation's base address is a multiple of <i>alignment</i>. The requested <i>alignment</i> must be a power of 2. Behavior is undefined if <i>size</i> is not an integral multiple of <i>alignment</i>.</p>
<p>The realloc() function changes the size of the previously allocated memory referenced by <i>ptr</i> to <i>size</i> bytes. The contents of the memory are unchanged up to the lesser of the new and old sizes. If the new size is larger, the contents of the newly allocated portion of the memory are undefined. Upon success, the memory referenced by <i>ptr</i> is freed and a pointer to the newly allocated memory is returned. Note that realloc() may move the memory allocation, resulting in a different return value than <i>ptr</i>. If <i>ptr</i> is <b>NULL</b>, the realloc() function behaves identically to malloc() for the specified size.</p>
<p>The free() function causes the allocated memory referenced by <i>ptr</i> to be made available for future allocations. If <i>ptr</i> is <b>NULL</b>, no action occurs.</p>
<p>The free_sized() function is an extension of free() with a <i>size</i> parameter to allow the caller to pass in the allocation size as an optimization.</p>
<p>The free_aligned_sized() function accepts a <i>ptr</i> which was allocated with a requested <i>size</i> and <i>alignment</i>, causing the allocated memory referenced by <i>ptr</i> to be made available for future allocations.</p> <h3>Non-standard API</h3>
<p>The mallocx(), rallocx(), xallocx(), sallocx(), dallocx(), sdallocx(), and nallocx() functions all have a <i>flags</i> argument that can be used to specify options. The functions only check the options that are contextually relevant. Use bitwise or (|) operations to specify one or more of the following:</p>
<p><b>MALLOCX_LG_ALIGN(</b><b></b><i>la</i><b>) </b></p>
<p>Align the memory allocation to start at an address that is a multiple of (1 &lt;&lt; <i>la</i>). This macro does not validate that <i>la</i> is within the valid range.</p>
<p><b>MALLOCX_ALIGN(</b><b></b><i>a</i><b>) </b></p>
<p>Align the memory allocation to start at an address that is a multiple of <i>a</i>, where <i>a</i> is a power of two. This macro does not validate that <i>a</i> is a power of 2.</p>
<p><b>MALLOCX_ZERO</b></p>
<p>Initialize newly allocated memory to contain zero bytes. In the growing reallocation case, the real size prior to reallocation defines the boundary between untouched bytes and those that are initialized to contain zero bytes. If this macro is absent, newly allocated memory is uninitialized.</p>
<p><b>MALLOCX_TCACHE(</b><b></b><i>tc</i><b>) </b></p>
<p>Use the thread-specific cache (tcache) specified by the identifier <i>tc</i>, which must have been acquired via the tcache.create mallctl. This macro does not validate that <i>tc</i> specifies a valid identifier.</p>
<p><b>MALLOCX_TCACHE_NONE</b></p>
<p>Do not use a thread-specific cache (tcache). Unless <b>MALLOCX_TCACHE(</b><b></b><i>tc</i><b>)</b> or <b>MALLOCX_TCACHE_NONE</b> is specified, an automatically managed tcache will be used under many circumstances. This macro cannot be used in the same <i>flags</i> argument as <b>MALLOCX_TCACHE(</b><b></b><i>tc</i><b>)</b>.</p>
<p><b>MALLOCX_ARENA(</b><b></b><i>a</i><b>) </b></p>
<p>Use the arena specified by the index <i>a</i>. This macro has no effect for regions that were allocated via an arena other than the one specified. This macro does not validate that <i>a</i> specifies an arena index in the valid range.</p>
<p>The mallocx() function allocates at least <i>size</i> bytes of memory, and returns a pointer to the base address of the allocation. Behavior is undefined if <i>size</i> is <b>0</b>.</p>
<p>The rallocx() function resizes the allocation at <i>ptr</i> to be at least <i>size</i> bytes, and returns a pointer to the base address of the resulting allocation, which may or may not have moved from its original location. Behavior is undefined if <i>size</i> is <b>0</b>.</p>
<p>The xallocx() function resizes the allocation at <i>ptr</i> in place to be at least <i>size</i> bytes, and returns the real size of the allocation. If <i>extra</i> is non-zero, an attempt is made to resize the allocation to be at least (<i>size</i> + <i>extra</i>) bytes, though inability to allocate the extra byte(s) will not by itself result in failure to resize. Behavior is undefined if <i>size</i> is <b>0</b>, or if (<i>size</i> + <i>extra</i> &gt; <b>SIZE_T_MAX</b>).</p>
<p>The sallocx() function returns the real size of the allocation at <i>ptr</i>.</p>
<p>The dallocx() function causes the memory referenced by <i>ptr</i> to be made available for future allocations.</p>
<p>The sdallocx() function is an extension of dallocx() with a <i>size</i> parameter to allow the caller to pass in the allocation size as an optimization. The minimum valid input size is the original requested size of the allocation, and the maximum valid input size is the corresponding value returned by nallocx() or sallocx().</p>
<p>The nallocx() function allocates no memory, but it performs the same size computation as the mallocx() function, and returns the real size of the allocation that would result from the equivalent mallocx() function call, or <b>0</b> if the inputs exceed the maximum supported size class and/or alignment. Behavior is undefined if <i>size</i> is <b>0</b>.</p>
<p>The mallctl() function provides a general interface for introspecting the memory allocator, as well as setting modifiable parameters and triggering actions. The period-separated <i>name</i> argument specifies a location in a tree-structured namespace; see the MALLCTL NAMESPACE section for documentation on the tree contents. To read a value, pass a pointer via <i>oldp</i> to adequate space to contain the value, and a pointer to its length via <i>oldlenp</i>; otherwise pass <b>NULL</b> and <b>NULL</b>. Similarly, to write a value, pass a pointer to the value via <i>newp</i>, and its length via <i>newlen</i>; otherwise pass <b>NULL</b> and <b>0</b>.</p>
<p>The mallctlnametomib() function provides a way to avoid repeated name lookups for applications that repeatedly query the same portion of the namespace, by translating a name to a “Management Information Base” (MIB) that can be passed repeatedly to mallctlbymib(). Upon successful return from mallctlnametomib(), <i>mibp</i> contains an array of <i>*miblenp</i> integers, where <i>*miblenp</i> is the lesser of the number of components in <i>name</i> and the input value of <i>*miblenp</i>. Thus it is possible to pass a <i>*miblenp</i> that is smaller than the number of period-separated name components, which results in a partial MIB that can be used as the basis for constructing a complete MIB. For name components that are integers (e.g. the 2 in arenas.bin.2.size), the corresponding MIB component will always be that integer. Therefore, it is legitimate to construct code like the following:</p>
 <pre>unsigned nbins, i;
size_t mib[4];
size_t len, miblen;
len = sizeof(nbins);
mallctl(&quot;arenas.nbins&quot;, &amp;nbins, &amp;len, NULL, 0);
miblen = 4;
mallctlnametomib(&quot;arenas.bin.0.size&quot;, mib, &amp;miblen);
for (i = 0; i &lt; nbins; i++) {
	size_t bin_size;
	mib[2] = i;
	len = sizeof(bin_size);
	mallctlbymib(mib, miblen, (void *)&amp;bin_size, &amp;len, NULL, 0);
	/* Do something with bin_size... */
}</pre> 

<p>The malloc_stats_print() function writes summary statistics via the <i>write_cb</i> callback function pointer and <i>cbopaque</i> data passed to <i>write_cb</i>, or malloc_message() if <i>write_cb</i> is <b>NULL</b>. The statistics are presented in human-readable form unless “J” is specified as a character within the <i>opts</i> string, in which case the statistics are presented in <b>JSON format</b>[2]. This function can be called repeatedly. General information that never changes during execution can be omitted by specifying “g” as a character within the <i>opts</i> string. Note that malloc_stats_print() uses the mallctl*() functions internally, so inconsistent statistics can be reported if multiple threads use these functions simultaneously. If <b>--enable-stats</b> is specified during configuration, “m”, “d”, and “a” can be specified to omit merged arena, destroyed merged arena, and per arena statistics, respectively; “b” and “l” can be specified to omit per size class statistics for bins and large objects, respectively; “x” can be specified to omit all mutex statistics; “e” can be used to omit extent statistics. Unrecognized characters are silently ignored. Note that thread caching may prevent some statistics from being completely up to date, since extra locking would be required to merge counters that track thread cache operations.</p>
<p>The malloc_usable_size() function returns the usable size of the allocation pointed to by <i>ptr</i>. The return value may be larger than the size that was requested during allocation. The malloc_usable_size() function is not a mechanism for in-place realloc(); rather it is provided solely as a tool for introspection purposes. Any discrepancy between the requested allocation size and the size reported by malloc_usable_size() should not be depended on, since such behavior is entirely implementation-dependent.</p> <h3>Interactions Between the Standard and Non-standard APIs</h3>
<p>Generally speaking it is permissible to pass pointers obtained from the standard API to the non-standard API and vice versa (e.g. calling free() with a pointer returned by a call to mallocx(), calling sdallocx() with a pointer returned by a call to calloc()). There are however a few exceptions. In keeping with the C23 standard – which forbids calling free_sized() on a pointer returned by aligned_alloc(), mandating that either free_aligned_sized() or free() be used instead – using any combination of the standard and non-standard APIs in an equivalent fashion (i.e. taking a pointer which was allocated with an explicitly requested alignment and attempting to free it via an API that accepts a size hint, without also providing the alignment hint) is likewise forbidden.</p> <h2>TUNING</h2>
<p>Once, when the first call is made to one of the memory allocation routines, the allocator initializes its internals based in part on various options that can be specified at compile- or run-time.</p>
<p>The string specified via <b>--with-malloc-conf</b>, the string pointed to by the global variable <i>malloc_conf</i>, the “name” of the file referenced by the symbolic link named /etc/malloc.conf, and the value of the environment variable <b>MALLOC_CONF</b>, will be interpreted, in that order, from left to right as options. Note that <i>malloc_conf</i> may be read before main() is entered, so the declaration of <i>malloc_conf</i> should specify an initializer that contains the final value to be read by jemalloc. <b>--with-malloc-conf</b> and <i>malloc_conf</i> are compile-time mechanisms, whereas /etc/malloc.conf and <b>MALLOC_CONF</b> can be safely set any time prior to program invocation.</p>
<p>An options string is a comma-separated list of option:value pairs. There is one key corresponding to each opt.* mallctl (see the MALLCTL NAMESPACE section for options documentation). For example, abort:true,narenas:1 sets the opt.abort and opt.narenas options. Some options have boolean values (true/false), others have integer values (base 8, 10, or 16, depending on prefix), and yet others have raw string values.</p> <h2>IMPLEMENTATION NOTES</h2>
<p>Traditionally, allocators have used <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2) to obtain memory, which is suboptimal for several reasons, including race conditions, increased fragmentation, and artificial limitations on maximum usable memory. If <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2) is supported by the operating system, this allocator uses both <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) and <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2), in that order of preference; otherwise only <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) is used.</p>
<p>This allocator uses multiple arenas in order to reduce lock contention for threaded programs on multi-processor systems. This works well with regard to threading scalability, but incurs some costs. There is a small fixed per-arena overhead, and additionally, arenas manage memory completely independently of each other, which means a small fixed increase in overall memory fragmentation. These overheads are not generally an issue, given the number of arenas normally used. Note that using substantially more arenas than the default is not likely to improve performance, mainly due to reduced cache performance. However, it may make sense to reduce the number of arenas if an application does not make much use of the allocation functions.</p>
<p>In addition to multiple arenas, this allocator supports thread-specific caching, in order to make it possible to completely avoid synchronization for most allocation requests. Such caching allows very fast allocation in the common case, but it increases memory usage and fragmentation, since a bounded number of objects can remain allocated in each thread cache.</p>
<p>Memory is conceptually broken into extents. Extents are always aligned to multiples of the page size. This alignment makes it possible to find metadata for user objects quickly. User objects are broken into two categories according to size: small and large. Contiguous small objects comprise a slab, which resides within a single extent, whereas large objects each have their own extents backing them.</p>
<p>Small objects are managed in groups by slabs. Each slab maintains a bitmap to track which regions are in use. Allocation requests that are no more than half the quantum (8 or 16, depending on architecture) are rounded up to the nearest power of two that is at least sizeof(<b>double</b>). All other object size classes are multiples of the quantum, spaced such that there are four size classes for each doubling in size, which limits internal fragmentation to approximately 20% for all but the smallest size classes. Small size classes are smaller than four times the page size, and large size classes extend from four times the page size up to the largest size class that does not exceed <b>PTRDIFF_MAX</b>.</p>
<p>Allocations are packed tightly together, which can be an issue for multi-threaded applications. If you need to assure that allocations do not suffer from cacheline sharing, round your allocation requests up to the nearest multiple of the cacheline size, or specify cacheline alignment when allocating.</p>
<p>The realloc(), rallocx(), and xallocx() functions may resize allocations without moving them under limited circumstances. Unlike the *allocx() API, the standard API does not officially round up the usable size of an allocation to the nearest size class, so technically it is necessary to call realloc() to grow e.g. a 9-byte allocation to 16 bytes, or shrink a 16-byte allocation to 9 bytes. Growth and shrinkage trivially succeeds in place as long as the pre-size and post-size both round up to the same size class. No other API guarantees are made regarding in-place resizing, but the current implementation also tries to resize large allocations in place, as long as the pre-size and post-size are both large. For shrinkage to succeed, the extent allocator must support splitting (see arena.&lt;i&gt;.extent_hooks). Growth only succeeds if the trailing memory is currently available, and the extent allocator supports merging.</p>
<p>Assuming 4 KiB pages and a 16-byte quantum on a 64-bit system, the size classes in each category are as shown in Table 1.</p>
<p><b>Table 1. Size classes</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Category</b></td> <td style="text-align: right;"><b>Spacing</b></td> <td><b>Size</b></td> </tr> <tr> <td rowspan="9">Small</td> <td style="text-align: right;">lg</td> <td>[8]</td> </tr> <tr> <td style="text-align: right;">16</td> <td>[16, 32, 48, 64, 80, 96, 112, 128]</td> </tr> <tr> <td style="text-align: right;">32</td> <td>[160, 192, 224, 256]</td> </tr> <tr> <td style="text-align: right;">64</td> <td>[320, 384, 448, 512]</td> </tr> <tr> <td style="text-align: right;">128</td> <td>[640, 768, 896, 1024]</td> </tr> <tr> <td style="text-align: right;">256</td> <td>[1280, 1536, 1792, 2048]</td> </tr> <tr> <td style="text-align: right;">512</td> <td>[2560, 3072, 3584, 4096]</td> </tr> <tr> <td style="text-align: right;">1 KiB</td> <td>[5 KiB, 6 KiB, 7 KiB, 8 KiB]</td> </tr> <tr> <td style="text-align: right;">2 KiB</td> <td>[10 KiB, 12 KiB, 14 KiB]</td> </tr> <tr> <td rowspan="16">Large</td> <td style="text-align: right;">2 KiB</td> <td>[16 KiB]</td> </tr> <tr> <td style="text-align: right;">4 KiB</td> <td>[20 KiB, 24 KiB, 28 KiB, 32 KiB]</td> </tr> <tr> <td style="text-align: right;">8 KiB</td> <td>[40 KiB, 48 KiB, 56 KiB, 64 KiB]</td> </tr> <tr> <td style="text-align: right;">16 KiB</td> <td>[80 KiB, 96 KiB, 112 KiB, 128 KiB]</td> </tr> <tr> <td style="text-align: right;">32 KiB</td> <td>[160 KiB, 192 KiB, 224 KiB, 256 KiB]</td> </tr> <tr> <td style="text-align: right;">64 KiB</td> <td>[320 KiB, 384 KiB, 448 KiB, 512 KiB]</td> </tr> <tr> <td style="text-align: right;">128 KiB</td> <td>[640 KiB, 768 KiB, 896 KiB, 1 MiB]</td> </tr> <tr> <td style="text-align: right;">256 KiB</td> <td>[1280 KiB, 1536 KiB, 1792 KiB, 2 MiB]</td> </tr> <tr> <td style="text-align: right;">512 KiB</td> <td>[2560 KiB, 3 MiB, 3584 KiB, 4 MiB]</td> </tr> <tr> <td style="text-align: right;">1 MiB</td> <td>[5 MiB, 6 MiB, 7 MiB, 8 MiB]</td> </tr> <tr> <td style="text-align: right;">2 MiB</td> <td>[10 MiB, 12 MiB, 14 MiB, 16 MiB]</td> </tr> <tr> <td style="text-align: right;">4 MiB</td> <td>[20 MiB, 24 MiB, 28 MiB, 32 MiB]</td> </tr> <tr> <td style="text-align: right;">8 MiB</td> <td>[40 MiB, 48 MiB, 56 MiB, 64 MiB]</td> </tr> <tr> <td style="text-align: right;">...</td> <td>...</td> </tr> <tr> <td style="text-align: right;">512 PiB</td> <td>[2560 PiB, 3 EiB, 3584 PiB, 4 EiB]</td> </tr> <tr> <td style="text-align: right;">1 EiB</td> <td>[5 EiB, 6 EiB, 7 EiB]</td> </tr>
</table>
 <h2>MALLCTL NAMESPACE</h2>
<p>The following names are defined in the namespace accessible via the <br/> mallctl*() functions. Value types are specified in parentheses, their readable/writable statuses are encoded as rw, r-, -w, or --, and required build configuration flags follow, if any. A name element encoded as &lt;i&gt; or &lt;j&gt; indicates an integer component, where the integer varies from 0 to some upper value that must be determined via introspection. In the case of stats.arenas.&lt;i&gt;.* and arena.&lt;i&gt;.{initialized,purge,decay,dss}, &lt;i&gt; equal to <b>MALLCTL_ARENAS_ALL</b> can be used to operate on all arenas or access the summation of statistics from all arenas; similarly &lt;i&gt; equal to <b>MALLCTL_ARENAS_DESTROYED</b> can be used to access the summation of statistics from all destroyed arenas. These constants can be utilized either via mallctlnametomib() followed by mallctlbymib(), or via code such as the following:</p>
 <pre>#define STRINGIFY_HELPER(x) #x
#define STRINGIFY(x) STRINGIFY_HELPER(x)
mallctl(&quot;arena.&quot; STRINGIFY(MALLCTL_ARENAS_ALL) &quot;.decay&quot;,
    NULL, NULL, NULL, 0);</pre> <p>Take special note of the epoch mallctl, which controls refreshing of cached dynamic statistics.</p>
<p>version (<b>const char *</b>) r-</p>
<p>Return the jemalloc version string.</p>
<p>epoch (<b>uint64_t</b>) rw</p>
<p>If a value is passed in, refresh the data from which the mallctl*() functions report values, and increment the epoch. Return the current epoch. This is useful for detecting whether another thread caused a refresh.</p>
<p>background_thread (<b>bool</b>) rw</p>
<p>Enable/disable internal background worker threads. When set to true, background threads are created on demand (the number of background threads will be no more than the number of CPUs or active arenas). Threads run periodically, and handle purging asynchronously. When switching off, background threads are terminated synchronously. Note that after <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) function, the state in the child process will be disabled regardless the state in parent process. See stats.background_thread for related stats. opt.background_thread can be used to set the default option. This option is only available on selected pthread-based platforms.</p>
<p>max_background_threads (<b>size_t</b>) rw</p>
<p>Maximum number of background worker threads that will be created. This value is capped at opt.max_background_threads at startup.</p>
<p>config.cache_oblivious (<b>bool</b>) r-</p>
<p><b>--enable-cache-oblivious</b> was specified during build configuration.</p>
<p>config.debug (<b>bool</b>) r-</p>
<p><b>--enable-debug</b> was specified during build configuration.</p>
<p>config.fill (<b>bool</b>) r-</p>
<p><b>--enable-fill</b> was specified during build configuration.</p>
<p>config.lazy_lock (<b>bool</b>) r-</p>
<p><b>--enable-lazy-lock</b> was specified during build configuration.</p>
<p>config.malloc_conf (<b>const char *</b>) r-</p>
<p>Embedded configure-time-specified run-time options string, empty unless <b>--with-malloc-conf</b> was specified during build configuration.</p>
<p>config.prof (<b>bool</b>) r-</p>
<p><b>--enable-prof</b> was specified during build configuration.</p>
<p>config.prof_libgcc (<b>bool</b>) r-</p>
<p><b>--disable-prof-libgcc</b> was not specified during build configuration.</p>
<p>config.prof_libunwind (<b>bool</b>) r-</p>
<p><b>--enable-prof-libunwind</b> was specified during build configuration.</p>
<p>config.stats (<b>bool</b>) r-</p>
<p><b>--enable-stats</b> was specified during build configuration.</p>
<p>config.utrace (<b>bool</b>) r-</p>
<p><b>--enable-utrace</b> was specified during build configuration.</p>
<p>config.xmalloc (<b>bool</b>) r-</p>
<p><b>--enable-xmalloc</b> was specified during build configuration.</p>
<p>opt.abort (<b>bool</b>) r-</p>
<p>Abort-on-warning enabled/disabled. If true, most warnings are fatal. Note that runtime option warnings are not included (see opt.abort_conf for that). The process will call <b><a href="/docs/linux/man/3-abort/">abort</a></b>(3) in these cases. This option is disabled by default unless <b>--enable-debug</b> is specified during configuration, in which case it is enabled by default.</p>
<p>opt.confirm_conf (<b>bool</b>) r-</p>
<p>Confirm-runtime-options-when-program-starts enabled/disabled. If true, the string specified via <b>--with-malloc-conf</b>, the string pointed to by the global variable <i>malloc_conf</i>, the “name” of the file referenced by the symbolic link named /etc/malloc.conf, and the value of the environment variable <b>MALLOC_CONF</b>, will be printed in order. Then, each option being set will be individually printed. This option is disabled by default.</p>
<p>opt.abort_conf (<b>bool</b>) r-</p>
<p>Abort-on-invalid-configuration enabled/disabled. If true, invalid runtime options are fatal. The process will call <b><a href="/docs/linux/man/3-abort/">abort</a></b>(3) in these cases. This option is disabled by default unless <b>--enable-debug</b> is specified during configuration, in which case it is enabled by default.</p>
<p>opt.cache_oblivious (<b>bool</b>) r-</p>
<p>Enable / Disable cache-oblivious large allocation alignment, for large requests with no alignment constraints. If this feature is disabled, all large allocations are page-aligned as an implementation artifact, which can severely harm CPU cache utilization. However, the cache-oblivious layout comes at the cost of one extra page per large allocation, which in the most extreme case increases physical memory usage for the 16 KiB size class to 20 KiB. This option is enabled by default.</p>
<p>opt.metadata_thp (<b>const char *</b>) r-</p>
<p>Controls whether to allow jemalloc to use transparent huge page (THP) for internal metadata (see stats.metadata). “always” allows such usage. “auto” uses no THP initially, but may begin to do so when metadata usage reaches certain level. The default is “disabled”.</p>
<p>opt.trust_madvise (<b>bool</b>) r-</p>
<p>If true, do not perform runtime check for MADV_DONTNEED, to check that it actually zeros pages. The default is disabled on Linux and enabled elsewhere.</p>
<p>opt.retain (<b>bool</b>) r-</p>
<p>If true, retain unused virtual memory for later reuse rather than discarding it by calling <b><a href="/docs/linux/man/2-munmap/">munmap</a></b>(2) or equivalent (see stats.retained for related details). It also makes jemalloc use <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) or equivalent in a more greedy way, mapping larger chunks in one go. This option is disabled by default unless discarding virtual memory is known to trigger platform-specific performance problems, namely 1) for [64-bit] Linux, which has a quirk in its virtual memory allocation algorithm that causes semi-permanent VM map holes under normal jemalloc operation; and 2) for [64-bit] Windows, which disallows split / merged regions with <i></i><b>MEM_RELEASE</b>. Although the same issues may present on 32-bit platforms as well, retaining virtual memory for 32-bit Linux and Windows is disabled by default due to the practical possibility of address space exhaustion.</p>
<p>opt.dss (<b>const char *</b>) r-</p>
<p>dss (<b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2)) allocation precedence as related to <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) allocation. The following settings are supported if <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2) is supported by the operating system: “disabled”, “primary”, and “secondary”; otherwise only “disabled” is supported. The default is “secondary” if <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2) is supported by the operating system; “disabled” otherwise.</p>
<p>opt.narenas (<b>unsigned</b>) r-</p>
<p>Maximum number of arenas to use for automatic multiplexing of threads and arenas. The default is four times the number of CPUs, or one if there is a single CPU.</p>
<p>opt.oversize_threshold (<b>size_t</b>) r-</p>
<p>The threshold in bytes of which requests are considered oversize. Allocation requests with greater sizes are fulfilled from a dedicated arena (automatically managed, however not within narenas), in order to reduce fragmentation by not mixing huge allocations with small ones. In addition, the decay API guarantees on the extents greater than the specified threshold may be overridden. Note that requests with arena index specified via <b>MALLOCX_ARENA</b>, or threads associated with explicit arenas will not be considered. The default threshold is 8MiB. Values not within large size classes disables this feature.</p>
<p>opt.percpu_arena (<b>const char *</b>) r-</p>
<p>Per CPU arena mode. Use the “percpu” setting to enable this feature, which uses number of CPUs to determine number of arenas, and bind threads to arenas dynamically based on the CPU the thread runs on currently. “phycpu” setting uses one arena per physical CPU, which means the two hyper threads on the same CPU share one arena. Note that no runtime checking regarding the availability of hyper threading is done at the moment. When set to “disabled”, narenas and thread to arena association will not be impacted by this option. The default is “disabled”.</p>
<p>opt.background_thread (<b>bool</b>) r-</p>
<p>Internal background worker threads enabled/disabled. Because of potential circular dependencies, enabling background thread using this option may cause crash or deadlock during initialization. For a reliable way to use this feature, see background_thread for dynamic control options and details. This option is disabled by default.</p>
<p>opt.max_background_threads (<b>size_t</b>) r-</p>
<p>Maximum number of background threads that will be created if background_thread is set. Defaults to 4.</p>
<p>opt.dirty_decay_ms (<b>ssize_t</b>) r-</p>
<p>Approximate time in milliseconds from the creation of a set of unused dirty pages until an equivalent set of unused dirty pages is purged (i.e. converted to muzzy via e.g. madvise(<i>...</i><i></i><b>MADV_FREE</b>) if supported by the operating system, or converted to clean otherwise) and/or reused. Dirty pages are defined as previously having been potentially written to by the application, and therefore consuming physical memory, yet having no current use. The pages are incrementally purged according to a sigmoidal decay curve that starts and ends with zero purge rate. A decay time of 0 causes all unused dirty pages to be purged immediately upon creation. A decay time of -1 disables purging. The default decay time is 10 seconds. See arenas.dirty_decay_ms and arena.&lt;i&gt;.dirty_decay_ms for related dynamic control options. See opt.muzzy_decay_ms for a description of muzzy pages. Note that when the oversize_threshold feature is enabled, the arenas reserved for oversize requests may have its own default decay settings.</p>
<p>opt.muzzy_decay_ms (<b>ssize_t</b>) r-</p>
<p>Approximate time in milliseconds from the creation of a set of unused muzzy pages until an equivalent set of unused muzzy pages is purged (i.e. converted to clean) and/or reused. Muzzy pages are defined as previously having been unused dirty pages that were subsequently purged in a manner that left them subject to the reclamation whims of the operating system (e.g. madvise(<i>...</i><i></i><b>MADV_FREE</b>)), and therefore in an indeterminate state. The pages are incrementally purged according to a sigmoidal decay curve that starts and ends with zero purge rate. A decay time of 0 causes all unused muzzy pages to be purged immediately upon creation. A decay time of -1 disables purging. Muzzy decay is disabled by default (with decay time 0). See arenas.muzzy_decay_ms and arena.&lt;i&gt;.muzzy_decay_ms for related dynamic control options.</p>
<p>opt.lg_extent_max_active_fit (<b>size_t</b>) r-</p>
<p>When reusing dirty extents, this determines the (log base 2 of the) maximum ratio between the size of the active extent selected (to split off from) and the size of the requested allocation. This prevents the splitting of large active extents for smaller allocations, which can reduce fragmentation over the long run (especially for non-active extents). Lower value may reduce fragmentation, at the cost of extra active extents. The default value is 6, which gives a maximum ratio of 64 (2^6).</p>
<p>opt.stats_print (<b>bool</b>) r-</p>
<p>Enable/disable statistics printing at exit. If enabled, the malloc_stats_print() function is called at program exit via an <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3) function. opt.stats_print_opts can be combined to specify output options. If <b>--enable-stats</b> is specified during configuration, this has the potential to cause deadlock for a multi-threaded process that exits while one or more threads are executing in the memory allocation functions. Furthermore, atexit() may allocate memory during application initialization and then deadlock internally when jemalloc in turn calls atexit(), so this option is not universally usable (though the application can register its own atexit() function with equivalent functionality). Therefore, this option should only be used with care; it is primarily intended as a performance tuning aid during application development. This option is disabled by default.</p>
<p>opt.stats_print_opts (<b>const char *</b>) r-</p>
<p>Options (the <i>opts</i> string) to pass to the malloc_stats_print() at exit (enabled through opt.stats_print). See available options in malloc_stats_print(). Has no effect unless opt.stats_print is enabled. The default is “”.</p>
<p>opt.stats_interval (<b>int64_t</b>) r-</p>
<p>Average interval between statistics outputs, as measured in bytes of allocation activity. The actual interval may be sporadic because decentralized event counters are used to avoid synchronization bottlenecks. The output may be triggered on any thread, which then calls malloc_stats_print(). opt.stats_interval_opts can be combined to specify output options. By default, interval-triggered stats output is disabled (encoded as -1).</p>
<p>opt.stats_interval_opts (<b>const char *</b>) r-</p>
<p>Options (the <i>opts</i> string) to pass to the malloc_stats_print() for interval based statistics printing (enabled through opt.stats_interval). See available options in malloc_stats_print(). Has no effect unless opt.stats_interval is enabled. The default is “”.</p>
<p>opt.junk (<b>const char *</b>) r- [<b>--enable-fill</b>]</p>
<p>Junk filling. If set to “alloc”, each byte of uninitialized allocated memory will be initialized to 0xa5. If set to “free”, all deallocated memory will be initialized to 0x5a. If set to “true”, both allocated and deallocated memory will be initialized, and if set to “false”, junk filling be disabled entirely. This is intended for debugging and will impact performance negatively. This option is “false” by default unless <b>--enable-debug</b> is specified during configuration, in which case it is “true” by default.</p>
<p>opt.zero (<b>bool</b>) r- [<b>--enable-fill</b>]</p>
<p>Zero filling enabled/disabled. If enabled, each byte of uninitialized allocated memory will be initialized to 0. Note that this initialization only happens once for each byte, so realloc() and rallocx() calls do not zero memory that was previously allocated. This is intended for debugging and will impact performance negatively. This option is disabled by default.</p>
<p>opt.utrace (<b>bool</b>) r- [<b>--enable-utrace</b>]</p>
<p>Allocation tracing based on <b>utrace</b>(2) enabled/disabled. This option is disabled by default.</p>
<p>opt.xmalloc (<b>bool</b>) r- [<b>--enable-xmalloc</b>]</p>
<p>Abort-on-out-of-memory enabled/disabled. If enabled, rather than returning failure for any allocation function, display a diagnostic message on <b>STDERR_FILENO</b> and cause the program to drop core (using <b><a href="/docs/linux/man/3-abort/">abort</a></b>(3)). If an application is designed to depend on this behavior, set the option at compile time by including the following in the source code:</p> <pre>malloc_conf = &quot;xmalloc:true&quot;;</pre> <p>This option is disabled by default.</p> <p>opt.tcache (<b>bool</b>) r-</p>
<p>Thread-specific caching (tcache) enabled/disabled. When there are multiple threads, each thread uses a tcache for objects up to a certain size. Thread-specific caching allows many allocations to be satisfied without performing any thread synchronization, at the cost of increased memory use. See the opt.tcache_max option for related tuning information. This option is enabled by default.</p>
<p>opt.tcache_max (<b>size_t</b>) r-</p>
<p>Maximum size class to cache in the thread-specific cache (tcache). At a minimum, the first size class is cached; and at a maximum, size classes up to 8 MiB can be cached. The default maximum is 32 KiB (2^15). As a convenience, this may also be set by specifying lg_tcache_max, which will be taken to be the base-2 logarithm of the setting of tcache_max.</p>
<p>opt.thp (<b>const char *</b>) r-</p>
<p>Transparent hugepage (THP) mode. Settings &quot;always&quot;, &quot;never&quot; and &quot;default&quot; are available if THP is supported by the operating system. The &quot;always&quot; setting enables transparent hugepage for all user memory mappings with <i></i><b>MADV_HUGEPAGE</b>; &quot;never&quot; ensures no transparent hugepage with <i></i><b>MADV_NOHUGEPAGE</b>; the default setting &quot;default&quot; makes no changes. Note that: this option does not affect THP for jemalloc internal metadata (see opt.metadata_thp); in addition, for arenas with customized extent_hooks, this option is bypassed as it is implemented as part of the default extent hooks.</p>
<p>opt.prof_bt_max (<b>unsigned</b>) r- [<b>--enable-prof</b>]</p>
<p>Maximum number of stack frames to record in profiling backtraces. The default is 128.</p>
<p>opt.prof (<b>bool</b>) r- [<b>--enable-prof</b>]</p>
<p>Memory profiling enabled/disabled. If enabled, profile memory allocation activity. See the opt.prof_active option for on-the-fly activation/deactivation. See the opt.lg_prof_sample option for probabilistic sampling control. See the opt.prof_accum option for control of cumulative sample reporting. See the opt.lg_prof_interval option for information on interval-triggered profile dumping, the opt.prof_gdump option for information on high-water-triggered profile dumping, and the opt.prof_final option for final profile dumping. Profile output is compatible with the <b>jeprof</b> command, which is based on the <b>pprof</b> that is developed as part of the <b>gperftools package</b>[3]. See HEAP PROFILE FORMAT for heap profile format documentation.</p>
<p>opt.prof_prefix (<b>const char *</b>) r- [<b>--enable-prof</b>]</p>
<p>Filename prefix for profile dumps. If the prefix is set to the empty string, no automatic dumps will occur; this is primarily useful for disabling the automatic final heap dump (which also disables leak reporting, if enabled). The default prefix is jeprof. This prefix value can be overridden by prof.prefix.</p>
<p>opt.prof_active (<b>bool</b>) r- [<b>--enable-prof</b>]</p>
<p>Profiling activated/deactivated. This is a secondary control mechanism that makes it possible to start the application with profiling enabled (see the opt.prof option) but inactive, then toggle profiling at any time during program execution with the prof.active mallctl. This option is enabled by default.</p>
<p>opt.prof_thread_active_init (<b>bool</b>) r- [<b>--enable-prof</b>]</p>
<p>Initial setting for thread.prof.active in newly created threads. The initial setting for newly created threads can also be changed during execution via the prof.thread_active_init mallctl. This option is enabled by default.</p>
<p>opt.lg_prof_sample (<b>size_t</b>) r- [<b>--enable-prof</b>]</p>
<p>Average interval (log base 2) between allocation samples, as measured in bytes of allocation activity. Increasing the sampling interval decreases profile fidelity, but also decreases the computational overhead. The default sample interval is 512 KiB (2^19 B).</p>
<p>opt.prof_accum (<b>bool</b>) r- [<b>--enable-prof</b>]</p>
<p>Reporting of cumulative object/byte counts in profile dumps enabled/disabled. If this option is enabled, every unique backtrace must be stored for the duration of execution. Depending on the application, this can impose a large memory overhead, and the cumulative counts are not always of interest. This option is disabled by default.</p>
<p>opt.prof_pid_namespace (<b>bool</b>) r- [<b>--enable-prof</b>]</p>
<p>Enable adding the pid namespace to the profile filename. Profiles are dumped to files named according to the pattern &lt;prefix&gt;.&lt;pid_namespace&gt;.&lt;pid&gt;.&lt;seq&gt;.i&lt;iseq&gt;.heap, where &lt;prefix&gt; is controlled by the opt.prof_prefix and prof.prefix options.</p>
<p>opt.lg_prof_interval (<b>ssize_t</b>) r- [<b>--enable-prof</b>]</p>
<p>Average interval (log base 2) between memory profile dumps, as measured in bytes of allocation activity. The actual interval between dumps may be sporadic because decentralized allocation counters are used to avoid synchronization bottlenecks. Profiles are dumped to files named according to the pattern &lt;prefix&gt;.&lt;pid&gt;.&lt;seq&gt;.i&lt;iseq&gt;.heap, where &lt;prefix&gt; is controlled by the opt.prof_prefix and prof.prefix options. By default, interval-triggered profile dumping is disabled (encoded as -1).</p>
<p>opt.prof_gdump (<b>bool</b>) r- [<b>--enable-prof</b>]</p>
<p>Set the initial state of prof.gdump, which when enabled triggers a memory profile dump every time the total virtual memory exceeds the previous maximum. This option is disabled by default.</p>
<p>opt.prof_final (<b>bool</b>) r- [<b>--enable-prof</b>]</p>
<p>Use an <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3) function to dump final memory usage to a file named according to the pattern &lt;prefix&gt;.&lt;pid&gt;.&lt;seq&gt;.f.heap, where &lt;prefix&gt; is controlled by the opt.prof_prefix and prof.prefix options. Note that atexit() may allocate memory during application initialization and then deadlock internally when jemalloc in turn calls atexit(), so this option is not universally usable (though the application can register its own atexit() function with equivalent functionality). This option is disabled by default.</p>
<p>opt.prof_leak (<b>bool</b>) r- [<b>--enable-prof</b>]</p>
<p>Leak reporting enabled/disabled. If enabled, use an <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3) function to report memory leaks detected by allocation sampling. See the opt.prof option for information on analyzing heap profile output. Works only when combined with opt.prof_final, otherwise does nothing. This option is disabled by default.</p>
<p>opt.prof_leak_error (<b>bool</b>) r- [<b>--enable-prof</b>]</p>
<p>Similar to opt.prof_leak, but makes the process exit with error code 1 if a memory leak is detected. This option supersedes opt.prof_leak, meaning that if both are specified, this option takes precedence. When enabled, also enables opt.prof_leak. Works only when combined with opt.prof_final, otherwise does nothing. This option is disabled by default.</p>
<p>opt.zero_realloc (<b>const char *</b>) r-</p>
<p>Determines the behavior of realloc() when passed a value of zero for the new size. “alloc” treats this as an allocation of size zero (and returns a non-null result except in case of resource exhaustion). “free” treats this as a deallocation of the pointer, and returns <b>NULL</b> without setting <i>errno</i>. “abort” aborts the process if zero is passed. The default is “free” on Linux and Windows, and “alloc” elsewhere.</p><p>There is considerable divergence of behaviors across implementations in handling this case. Many have the behavior of “free”. This can introduce security vulnerabilities, since a <b>NULL</b> return value indicates failure, and the continued validity of the passed-in pointer (per POSIX and C11). “alloc” is safe, but can cause leaks in programs that expect the common behavior. Programs intended to be portable and leak-free cannot assume either behavior, and must therefore never call realloc with a size of 0. The “abort” option enables these testing this behavior.</p> <p>opt.debug_double_free_max_scan (<b>unsigned</b>) r- [<b>--enable-debug</b>]</p>
<p>Maximum number of cached pointers to scan in the thread cache when checking for double-free errors on deallocation. When debug is enabled, each deallocation into the tcache scans up to this many recently cached pointers to detect whether the same pointer is being freed twice. Setting this to 0 disables the check. This option is set to 0 and has no effect when debug is not enabled. The default is 32.</p>
<p>opt.disable_large_size_classes (<b>bool</b>) r-</p>
<p>When enabled (the default), large allocations (i.e. allocations of size &gt;= <b>SC_LARGE_MINCLASS</b>) are rounded up to the nearest page boundary rather than the nearest large size class. This minimizes memory overhead, especially when using hugepages, at the cost of disabling the standard large size class hierarchy.</p>
<p>opt.process_madvise_max_batch (<b>size_t</b>) r-</p>
<p>Maximum number of memory regions to include in each <b><a href="/docs/linux/man/2-process_madvise/">process_madvise</a></b>(2) batch call. When set to 0 (the default), process_madvise is not used, and the standard <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2) is used instead. Setting this to a positive value enables batched purging via process_madvise, which can reduce the number of system calls needed for purging.</p>
<p>thread.arena (<b>unsigned</b>) rw</p>
<p>Get or set the arena associated with the calling thread. If the specified arena was not initialized beforehand (see the arena.i.initialized mallctl), it will be automatically initialized as a side effect of calling this interface.</p>
<p>thread.allocated (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Get the total number of bytes ever allocated by the calling thread. This counter has the potential to wrap around; it is up to the application to appropriately interpret the counter in such cases.</p>
<p>thread.allocatedp (<b>uint64_t *</b>) r- [<b>--enable-stats</b>]</p>
<p>Get a pointer to the the value that is returned by the thread.allocated mallctl. This is useful for avoiding the overhead of repeated mallctl*() calls. Note that the underlying counter should not be modified by the application.</p>
<p>thread.deallocated (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Get the total number of bytes ever deallocated by the calling thread. This counter has the potential to wrap around; it is up to the application to appropriately interpret the counter in such cases.</p>
<p>thread.deallocatedp (<b>uint64_t *</b>) r- [<b>--enable-stats</b>]</p>
<p>Get a pointer to the the value that is returned by the thread.deallocated mallctl. This is useful for avoiding the overhead of repeated mallctl*() calls. Note that the underlying counter should not be modified by the application.</p>
<p>thread.peak.read (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Get an approximation of the maximum value of the difference between the number of bytes allocated and the number of bytes deallocated by the calling thread since the last call to thread.peak.reset, or since the thread's creation if it has not called thread.peak.reset. No guarantees are made about the quality of the approximation, but jemalloc currently endeavors to maintain accuracy to within one hundred kilobytes.</p>
<p>thread.peak.reset (<b>void</b>) -- [<b>--enable-stats</b>]</p>
<p>Resets the counter for net bytes allocated in the calling thread to zero. This affects subsequent calls to thread.peak.read, but not the values returned by thread.allocated or thread.deallocated.</p>
<p>thread.tcache.enabled (<b>bool</b>) rw</p>
<p>Enable/disable calling thread's tcache. The tcache is implicitly flushed as a side effect of becoming disabled (see thread.tcache.flush).</p>
<p>thread.tcache.flush (<b>void</b>) --</p>
<p>Flush calling thread's thread-specific cache (tcache). This interface releases all cached objects and internal data structures associated with the calling thread's tcache. Ordinarily, this interface need not be called, since automatic periodic incremental garbage collection occurs, and the thread cache is automatically discarded when a thread exits. However, garbage collection is triggered by allocation activity, so it is possible for a thread that stops allocating/deallocating to retain its cache indefinitely, in which case the developer may find manual flushing useful.</p>
<p>thread.tcache.max (<b>size_t</b>) rw</p>
<p>Get or set the maximum cached size class (<i>tcache_max</i>) for the calling thread's tcache. The value is clamped to the maximum allowed limit and rounded up to the nearest size class boundary. Changing this value will resize the thread cache accordingly.</p>
<p>thread.tcache.ncached_max.read_sizeclass (<b>size_t</b>) rw</p>
<p>Query the maximum number of cached objects (<i>ncached_max</i>) for a given size class in the calling thread's tcache. The size class is passed in via <i>newp</i>, and the corresponding <i>ncached_max</i> is returned via <i>oldp</i>.</p>
<p>thread.tcache.ncached_max.write (<b>char *</b>) -w</p>
<p>Set the maximum number of cached objects (<i>ncached_max</i>) for size classes in the calling thread's tcache. The input is a string of pipe-separated settings, where each setting specifies a size range and a count, in the same format as the opt.tcache_ncached_max runtime option.</p>
<p>thread.prof.name (<b>const char *</b>) r- or -w [<b>--enable-prof</b>]</p>
<p>Get/set the descriptive name associated with the calling thread in memory profile dumps. An internal copy of the name string is created, so the input string need not be maintained after this interface completes execution. The output string of this interface should be copied for non-ephemeral uses, because multiple implementation details can cause asynchronous string deallocation. Furthermore, each invocation of this interface can only read or write; simultaneous read/write is not supported due to string lifetime limitations. The name string must be nil-terminated and comprised only of characters in the sets recognized by <b><a href="/docs/linux/man/3-isgraph/">isgraph</a></b>(3) and <b><a href="/docs/linux/man/3-isblank/">isblank</a></b>(3).</p>
<p>thread.prof.active (<b>bool</b>) rw [<b>--enable-prof</b>]</p>
<p>Control whether sampling is currently active for the calling thread. This is an activation mechanism in addition to prof.active; both must be active for the calling thread to sample. This flag is enabled by default.</p>
<p>thread.idle (<b>void</b>) --</p>
<p>Hints to jemalloc that the calling thread will be idle for some nontrivial period of time (say, on the order of seconds), and that doing some cleanup operations may be beneficial. There are no guarantees as to what specific operations will be performed; currently this flushes the caller's tcache and may (according to some heuristic) purge its associated arena.</p><p>This is not intended to be a general-purpose background activity mechanism, and threads should not wake up multiple times solely to call it. Rather, a thread waiting for a task should do a timed wait first, call thread.idle if no task appears in the timeout interval, and then do an untimed wait. For such a background activity mechanism, see background_thread.</p> <p>tcache.create (<b>unsigned</b>) r-</p>
<p>Create an explicit thread-specific cache (tcache) and return an identifier that can be passed to the <b>MALLOCX_TCACHE(</b><b></b><i>tc</i><b>)</b> macro to explicitly use the specified cache rather than the automatically managed one that is used by default. Each explicit cache can be used by only one thread at a time; the application must assure that this constraint holds.</p><p>If the amount of space supplied for storing the thread-specific cache identifier does not equal sizeof(<b>unsigned</b>), no thread-specific cache will be created, no data will be written to the space pointed by <i>oldp</i>, and <i>*oldlenp</i> will be set to 0.</p> <p>tcache.flush (<b>unsigned</b>) -w</p>
<p>Flush the specified thread-specific cache (tcache). The same considerations apply to this interface as to thread.tcache.flush, except that the tcache will never be automatically discarded.</p>
<p>tcache.destroy (<b>unsigned</b>) -w</p>
<p>Flush the specified thread-specific cache (tcache) and make the identifier available for use during a future tcache creation.</p>
<p>arena.&lt;i&gt;.initialized (<b>bool</b>) r-</p>
<p>Get whether the specified arena's statistics are initialized (i.e. the arena was initialized prior to the current epoch). This interface can also be nominally used to query whether the merged statistics corresponding to <b>MALLCTL_ARENAS_ALL</b> are initialized (always true).</p>
<p>arena.&lt;i&gt;.decay (<b>void</b>) --</p>
<p>Trigger decay-based purging of unused dirty/muzzy pages for arena &lt;i&gt;, or for all arenas if &lt;i&gt; equals <b>MALLCTL_ARENAS_ALL</b>. The proportion of unused dirty/muzzy pages to be purged depends on the current time; see opt.dirty_decay_ms and opt.muzy_decay_ms for details.</p>
<p>arena.&lt;i&gt;.purge (<b>void</b>) --</p>
<p>Purge all unused dirty pages for arena &lt;i&gt;, or for all arenas if &lt;i&gt; equals <b>MALLCTL_ARENAS_ALL</b>.</p>
<p>arena.&lt;i&gt;.reset (<b>void</b>) --</p>
<p>Discard all of the arena's extant allocations. This interface can only be used with arenas explicitly created via arenas.create. None of the arena's discarded/cached allocations may accessed afterward. As part of this requirement, all thread caches which were used to allocate/deallocate in conjunction with the arena must be flushed beforehand.</p>
<p>arena.&lt;i&gt;.destroy (<b>void</b>) --</p>
<p>Destroy the arena. Discard all of the arena's extant allocations using the same mechanism as for arena.&lt;i&gt;.reset (with all the same constraints and side effects), merge the arena stats into those accessible at arena index <b>MALLCTL_ARENAS_DESTROYED</b>, and then completely discard all metadata associated with the arena. Future calls to arenas.create may recycle the arena index. Destruction will fail if any threads are currently associated with the arena as a result of calls to thread.arena.</p>
<p>arena.&lt;i&gt;.name (<b>char *</b>) rw</p>
<p>Get or set a descriptive name for arena &lt;i&gt;. Arena names can be up to 32 characters long (including the null terminator); longer names are truncated. When reading, the caller passes a pointer to a pre-allocated buffer (of at least 32 bytes) via <i>oldp</i>, and <i>*oldlenp</i> must be sizeof(<b>char *</b>). Arena names are also included in the output of malloc_stats_print().</p>
<p>arena.&lt;i&gt;.dss (<b>const char *</b>) rw</p>
<p>Set the precedence of dss allocation as related to mmap allocation for arena &lt;i&gt;, or for all arenas if &lt;i&gt; equals <b>MALLCTL_ARENAS_ALL</b>. See opt.dss for supported settings.</p>
<p>arena.&lt;i&gt;.dirty_decay_ms (<b>ssize_t</b>) rw</p>
<p>Current per-arena approximate time in milliseconds from the creation of a set of unused dirty pages until an equivalent set of unused dirty pages is purged and/or reused. Each time this interface is set, all currently unused dirty pages are considered to have fully decayed, which causes immediate purging of all unused dirty pages unless the decay time is set to -1 (i.e. purging disabled). See opt.dirty_decay_ms for additional information.</p>
<p>arena.&lt;i&gt;.muzzy_decay_ms (<b>ssize_t</b>) rw</p>
<p>Current per-arena approximate time in milliseconds from the creation of a set of unused muzzy pages until an equivalent set of unused muzzy pages is purged and/or reused. Each time this interface is set, all currently unused muzzy pages are considered to have fully decayed, which causes immediate purging of all unused muzzy pages unless the decay time is set to -1 (i.e. purging disabled). See opt.muzzy_decay_ms for additional information.</p>
<p>arena.&lt;i&gt;.retain_grow_limit (<b>size_t</b>) rw</p>
<p>Maximum size to grow retained region (only relevant when opt.retain is enabled). This controls the maximum increment to expand virtual memory, or allocation through arena.&lt;i&gt;extent_hooks. In particular, if customized extent hooks reserve physical memory (e.g. 1G huge pages), this is useful to control the allocation hook's input size. The default is no limit.</p>
<p>arena.&lt;i&gt;.extent_hooks (<b>extent_hooks_t *</b>) rw</p>
<p>Get or set the extent management hook functions for arena &lt;i&gt;. The functions must be capable of operating on all extant extents associated with arena &lt;i&gt;, usually by passing unknown extents to the replaced functions. In practice, it is feasible to control allocation for arenas explicitly created via arenas.create such that all extents originate from an application-supplied extent allocator (by specifying the custom extent hook functions during arena creation). However, the API guarantees for the automatically created arenas may be relaxed -- hooks set there may be called in a &quot;best effort&quot; fashion; in addition there may be extents created prior to the application having an opportunity to take over extent allocation.</p> <pre>typedef extent_hooks_s extent_hooks_t;
struct extent_hooks_s {
	extent_alloc_t		*alloc;
	extent_dalloc_t		*dalloc;
	extent_destroy_t	*destroy;
	extent_commit_t		*commit;
	extent_decommit_t	*decommit;
	extent_purge_t		*purge_lazy;
	extent_purge_t		*purge_forced;
	extent_split_t		*split;
	extent_merge_t		*merge;
};</pre> <p>The <b>extent_hooks_t</b> structure comprises function pointers which are described individually below. jemalloc uses these functions to manage extent lifetime, which starts off with allocation of mapped committed memory, in the simplest case followed by deallocation. However, there are performance and platform reasons to retain extents for later reuse. Cleanup attempts cascade from deallocation to decommit to forced purging to lazy purging, which gives the extent management functions opportunities to reject the most permanent cleanup operations in favor of less permanent (and often less costly) operations. All operations except allocation can be universally opted out of by setting the hook pointers to <b>NULL</b>, or selectively opted out of by returning failure. Note that once the extent hook is set, the structure is accessed directly by the associated arenas, so it must remain valid for the entire lifetime of the arenas.</p>
<p><b>typedef void *(extent_alloc_t)(extent_hooks_t *</b><i>extent_hooks</i><b>, void *</b><i>new_addr</i><b>, size_t </b><i>size</i><b>, size_t </b><i>alignment</i><b>, bool *</b><i>zero</i><b>, bool *</b><i>commit</i><b>, unsigned </b><i>arena_ind</i><b>);</b></p>
  <p>An extent allocation function conforms to the <b>extent_alloc_t</b> type and upon success returns a pointer to <i>size</i> bytes of mapped memory on behalf of arena <i>arena_ind</i> such that the extent's base address is a multiple of <i>alignment</i>, as well as setting <i>*zero</i> to indicate whether the extent is zeroed and <i>*commit</i> to indicate whether the extent is committed. Upon error the function returns <b>NULL</b> and leaves <i>*zero</i> and <i>*commit</i> unmodified. The <i>size</i> parameter is always a multiple of the page size. The <i>alignment</i> parameter is always a power of two at least as large as the page size. Zeroing is mandatory if <i>*zero</i> is true upon function entry. Committing is mandatory if <i>*commit</i> is true upon function entry. If <i>new_addr</i> is not <b>NULL</b>, the returned pointer must be <i>new_addr</i> on success or <b>NULL</b> on error. Committed memory may be committed in absolute terms as on a system that does not overcommit, or in implicit terms as on a system that overcommits and satisfies physical memory needs on demand via soft page faults. Note that replacing the default extent allocation function makes the arena's arena.&lt;i&gt;.dss setting irrelevant.</p>
<p><b>typedef bool (extent_dalloc_t)(extent_hooks_t *</b><i>extent_hooks</i><b>, void *</b><i>addr</i><b>, size_t </b><i>size</i><b>, bool </b><i>committed</i><b>, unsigned </b><i>arena_ind</i><b>);</b></p>
  <p>An extent deallocation function conforms to the <b>extent_dalloc_t</b> type and deallocates an extent at given <i>addr</i> and <i>size</i> with <i>committed</i>/decommited memory as indicated, on behalf of arena <i>arena_ind</i>, returning false upon success. If the function returns true, this indicates opt-out from deallocation; the virtual memory mapping associated with the extent remains mapped, in the same commit state, and available for future use, in which case it will be automatically retained for later reuse.</p>
<p><b>typedef void (extent_destroy_t)(extent_hooks_t *</b><i>extent_hooks</i><b>, void *</b><i>addr</i><b>, size_t </b><i>size</i><b>, bool </b><i>committed</i><b>, unsigned </b><i>arena_ind</i><b>);</b></p>
  <p>An extent destruction function conforms to the <b>extent_destroy_t</b> type and unconditionally destroys an extent at given <i>addr</i> and <i>size</i> with <i>committed</i>/decommited memory as indicated, on behalf of arena <i>arena_ind</i>. This function may be called to destroy retained extents during arena destruction (see arena.&lt;i&gt;.destroy).</p>
<p><b>typedef bool (extent_commit_t)(extent_hooks_t *</b><i>extent_hooks</i><b>, void *</b><i>addr</i><b>, size_t </b><i>size</i><b>, size_t </b><i>offset</i><b>, size_t </b><i>length</i><b>, unsigned </b><i>arena_ind</i><b>);</b></p>
  <p>An extent commit function conforms to the <b>extent_commit_t</b> type and commits zeroed physical memory to back pages within an extent at given <i>addr</i> and <i>size</i> at <i>offset</i> bytes, extending for <i>length</i> on behalf of arena <i>arena_ind</i>, returning false upon success. Committed memory may be committed in absolute terms as on a system that does not overcommit, or in implicit terms as on a system that overcommits and satisfies physical memory needs on demand via soft page faults. If the function returns true, this indicates insufficient physical memory to satisfy the request.</p>
<p><b>typedef bool (extent_decommit_t)(extent_hooks_t *</b><i>extent_hooks</i><b>, void *</b><i>addr</i><b>, size_t </b><i>size</i><b>, size_t </b><i>offset</i><b>, size_t </b><i>length</i><b>, unsigned </b><i>arena_ind</i><b>);</b></p>
  <p>An extent decommit function conforms to the <b>extent_decommit_t</b> type and decommits any physical memory that is backing pages within an extent at given <i>addr</i> and <i>size</i> at <i>offset</i> bytes, extending for <i>length</i> on behalf of arena <i>arena_ind</i>, returning false upon success, in which case the pages will be committed via the extent commit function before being reused. If the function returns true, this indicates opt-out from decommit; the memory remains committed and available for future use, in which case it will be automatically retained for later reuse.</p>
<p><b>typedef bool (extent_purge_t)(extent_hooks_t *</b><i>extent_hooks</i><b>, void *</b><i>addr</i><b>, size_t </b><i>size</i><b>, size_t </b><i>offset</i><b>, size_t </b><i>length</i><b>, unsigned </b><i>arena_ind</i><b>);</b></p>
  <p>An extent purge function conforms to the <b>extent_purge_t</b> type and discards physical pages within the virtual memory mapping associated with an extent at given <i>addr</i> and <i>size</i> at <i>offset</i> bytes, extending for <i>length</i> on behalf of arena <i>arena_ind</i>. A lazy extent purge function (e.g. implemented via madvise(<i>...</i><i></i><b>MADV_FREE</b>)) can delay purging indefinitely and leave the pages within the purged virtual memory range in an indeterminite state, whereas a forced extent purge function immediately purges, and the pages within the virtual memory range will be zero-filled the next time they are accessed. If the function returns true, this indicates failure to purge.</p>
<p><b>typedef bool (extent_split_t)(extent_hooks_t *</b><i>extent_hooks</i><b>, void *</b><i>addr</i><b>, size_t </b><i>size</i><b>, size_t </b><i>size_a</i><b>, size_t </b><i>size_b</i><b>, bool </b><i>committed</i><b>, unsigned </b><i>arena_ind</i><b>);</b></p>
  <p>An extent split function conforms to the <b>extent_split_t</b> type and optionally splits an extent at given <i>addr</i> and <i>size</i> into two adjacent extents, the first of <i>size_a</i> bytes, and the second of <i>size_b</i> bytes, operating on <i>committed</i>/decommitted memory as indicated, on behalf of arena <i>arena_ind</i>, returning false upon success. If the function returns true, this indicates that the extent remains unsplit and therefore should continue to be operated on as a whole.</p>
<p><b>typedef bool (extent_merge_t)(extent_hooks_t *</b><i>extent_hooks</i><b>, void *</b><i>addr_a</i><b>, size_t </b><i>size_a</i><b>, void *</b><i>addr_b</i><b>, size_t </b><i>size_b</i><b>, bool </b><i>committed</i><b>, unsigned </b><i>arena_ind</i><b>);</b></p>
  <p>An extent merge function conforms to the <b>extent_merge_t</b> type and optionally merges adjacent extents, at given <i>addr_a</i> and <i>size_a</i> with given <i>addr_b</i> and <i>size_b</i> into one contiguous extent, operating on <i>committed</i>/decommitted memory as indicated, on behalf of arena <i>arena_ind</i>, returning false upon success. If the function returns true, this indicates that the extents remain distinct mappings and therefore should continue to be operated on independently.</p> <p>arenas.narenas (<b>unsigned</b>) r-</p>
<p>Current limit on number of arenas.</p>
<p>arenas.dirty_decay_ms (<b>ssize_t</b>) rw</p>
<p>Current default per-arena approximate time in milliseconds from the creation of a set of unused dirty pages until an equivalent set of unused dirty pages is purged and/or reused, used to initialize arena.&lt;i&gt;.dirty_decay_ms during arena creation. See opt.dirty_decay_ms for additional information.</p>
<p>arenas.muzzy_decay_ms (<b>ssize_t</b>) rw</p>
<p>Current default per-arena approximate time in milliseconds from the creation of a set of unused muzzy pages until an equivalent set of unused muzzy pages is purged and/or reused, used to initialize arena.&lt;i&gt;.muzzy_decay_ms during arena creation. See opt.muzzy_decay_ms for additional information.</p>
<p>arenas.quantum (<b>size_t</b>) r-</p>
<p>Quantum size.</p>
<p>arenas.page (<b>size_t</b>) r-</p>
<p>Page size.</p>
<p>arenas.hugepage (<b>size_t</b>) r-</p>
<p>Hugepage size. This value is also reported in the output of malloc_stats_print().</p>
<p>arenas.tcache_max (<b>size_t</b>) r-</p>
<p>Maximum thread-cached size class.</p>
<p>arenas.nbins (<b>unsigned</b>) r-</p>
<p>Number of bin size classes.</p>
<p>arenas.nhbins (<b>unsigned</b>) r-</p>
<p>Total number of thread cache bin size classes.</p>
<p>arenas.bin.&lt;i&gt;.size (<b>size_t</b>) r-</p>
<p>Maximum size supported by size class.</p>
<p>arenas.bin.&lt;i&gt;.nregs (<b>uint32_t</b>) r-</p>
<p>Number of regions per slab.</p>
<p>arenas.bin.&lt;i&gt;.slab_size (<b>size_t</b>) r-</p>
<p>Number of bytes per slab.</p>
<p>arenas.nlextents (<b>unsigned</b>) r-</p>
<p>Total number of large size classes.</p>
<p>arenas.lextent.&lt;i&gt;.size (<b>size_t</b>) r-</p>
<p>Maximum size supported by this large size class.</p>
<p>arenas.create (<b>unsigned</b>, <b>extent_hooks_t *</b>) rw</p>
<p>Explicitly create a new arena outside the range of automatically managed arenas, with optionally specified extent hooks, and return the new arena index.</p><p>If the amount of space supplied for storing the arena index does not equal sizeof(<b>unsigned</b>), no arena will be created, no data will be written to the space pointed by <i>oldp</i>, and <i>*oldlenp</i> will be set to 0.</p> <p>arenas.lookup (<b>unsigned</b>, <b>void*</b>) rw</p>
<p>Index of the arena to which an allocation belongs to.</p>
<p>prof.thread_active_init (<b>bool</b>) rw [<b>--enable-prof</b>]</p>
<p>Control the initial setting for thread.prof.active in newly created threads. See the opt.prof_thread_active_init option for additional information.</p>
<p>prof.active (<b>bool</b>) rw [<b>--enable-prof</b>]</p>
<p>Control whether sampling is currently active. See the opt.prof_active option for additional information, as well as the interrelated thread.prof.active mallctl.</p>
<p>prof.dump (<b>const char *</b>) -w [<b>--enable-prof</b>]</p>
<p>Dump a memory profile to the specified file, or if NULL is specified, to a file according to the pattern &lt;prefix&gt;.&lt;pid&gt;.&lt;seq&gt;.m&lt;mseq&gt;.heap, where &lt;prefix&gt; is controlled by the opt.prof_prefix and prof.prefix options.</p>
<p>prof.prefix (<b>const char *</b>) -w [<b>--enable-prof</b>]</p>
<p>Set the filename prefix for profile dumps. See opt.prof_prefix for the default setting. This can be useful to differentiate profile dumps such as from forked processes.</p>
<p>prof.gdump (<b>bool</b>) rw [<b>--enable-prof</b>]</p>
<p>When enabled, trigger a memory profile dump every time the total virtual memory exceeds the previous maximum. Profiles are dumped to files named according to the pattern &lt;prefix&gt;.&lt;pid&gt;.&lt;seq&gt;.u&lt;useq&gt;.heap, where &lt;prefix&gt; is controlled by the opt.prof_prefix and prof.prefix options.</p>
<p>prof.reset (<b>size_t</b>) -w [<b>--enable-prof</b>]</p>
<p>Reset all memory profile statistics, and optionally update the sample rate (see opt.lg_prof_sample and prof.lg_sample).</p>
<p>prof.lg_sample (<b>size_t</b>) r- [<b>--enable-prof</b>]</p>
<p>Get the current sample rate (see opt.lg_prof_sample).</p>
<p>prof.interval (<b>uint64_t</b>) r- [<b>--enable-prof</b>]</p>
<p>Average number of bytes allocated between interval-based profile dumps. See the opt.lg_prof_interval option for additional information.</p>
<p>approximate_stats.active (<b>size_t</b>) r-</p>
<p>Return the total number of bytes in active pages collected in an unsynchronized manner, without requiring an epoch update. As a result, this value should NOT be compared with other stats. For example, the relative ordering between approximate_stats.active and stats.active or stats.resident is not guaranteed. This interface is intended for lightweight monitoring where an approximate value is sufficient.</p>
<p>stats.allocated (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Total number of bytes allocated by the application.</p>
<p>stats.active (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Total number of bytes in active pages allocated by the application. This is a multiple of the page size, and greater than or equal to stats.allocated. This does not include stats.arenas.&lt;i&gt;.pdirty, stats.arenas.&lt;i&gt;.pmuzzy, nor pages entirely devoted to allocator metadata.</p>
<p>stats.metadata (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Total number of bytes dedicated to metadata, which comprise base allocations used for bootstrap-sensitive allocator metadata structures (see stats.arenas.&lt;i&gt;.base) and internal allocations (see stats.arenas.&lt;i&gt;.internal). Transparent huge page (enabled with opt.metadata_thp) usage is not considered.</p>
<p>stats.metadata_thp (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Number of transparent huge pages (THP) used for metadata. See stats.metadata and opt.metadata_thp) for details.</p>
<p>stats.resident (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Maximum number of bytes in physically resident data pages mapped by the allocator, comprising all pages dedicated to allocator metadata, pages backing active allocations, and unused dirty pages. This is a maximum rather than precise because pages may not actually be physically resident if they correspond to demand-zeroed virtual memory that has not yet been touched. This is a multiple of the page size, and is larger than stats.active.</p>
<p>stats.mapped (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Total number of bytes in active extents mapped by the allocator. This is larger than stats.active. This does not include inactive extents, even those that contain unused dirty pages, which means that there is no strict ordering between this and stats.resident.</p>
<p>stats.retained (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Total number of bytes in virtual memory mappings that were retained rather than being returned to the operating system via e.g. <b><a href="/docs/linux/man/2-munmap/">munmap</a></b>(2) or similar. Retained virtual memory is typically untouched, decommitted, or purged, so it has no strongly associated physical memory (see extent hooks for details). Retained memory is excluded from mapped memory statistics, e.g. stats.mapped.</p>
<p>stats.zero_reallocs (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Number of times that the realloc() was called with a non-<b>NULL</b> pointer argument and a <b>0</b> size argument. This is a fundamentally unsafe pattern in portable programs; see opt.zero_realloc for details.</p>
<p>stats.background_thread.num_threads (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Number of background threads running currently.</p>
<p>stats.background_thread.num_runs (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Total number of runs from all background threads.</p>
<p>stats.background_thread.run_interval (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Average run interval in nanoseconds of background threads.</p>
<p>stats.mutexes.ctl.{counter}; (<b>counter specific type</b>) r- [<b>--enable-stats</b>]</p>
<p>Statistics on <i>ctl</i> mutex (global scope; mallctl related). {counter} is one of the counters below:</p>
<p><i>num_ops</i> (<b>uint64_t</b>): Total number of lock acquisition operations on this mutex.</p><p><i>num_spin_acq</i> (<b>uint64_t</b>): Number of times the mutex was spin-acquired. When the mutex is currently locked and cannot be acquired immediately, a short period of spin-retry within jemalloc will be performed. Acquired through spin generally means the contention was lightweight and not causing context switches.</p>
<p><i>num_wait</i> (<b>uint64_t</b>): Number of times the mutex was wait-acquired, which means the mutex contention was not solved by spin-retry, and blocking operation was likely involved in order to acquire the mutex. This event generally implies higher cost / longer delay, and should be investigated if it happens often.</p>
<p><i>max_wait_time</i> (<b>uint64_t</b>): Maximum length of time in nanoseconds spent on a single wait-acquired lock operation. Note that to avoid profiling overhead on the common path, this does not consider spin-acquired cases.</p>
<p><i>total_wait_time</i> (<b>uint64_t</b>): Cumulative time in nanoseconds spent on wait-acquired lock operations. Similarly, spin-acquired cases are not considered.</p>
<p><i>max_num_thds</i> (<b>uint32_t</b>): Maximum number of threads waiting on this mutex simultaneously. Similarly, spin-acquired cases are not considered.</p>
<p><i>num_owner_switch</i> (<b>uint64_t</b>): Number of times the current mutex owner is different from the previous one. This event does not generally imply an issue; rather it is an indicator of how often the protected data are accessed by different threads.</p> <p>stats.mutexes.background_thread.{counter} (<b>counter specific type</b>) r- [<b>--enable-stats</b>]</p>
<p>Statistics on <i>background_thread</i> mutex (global scope; background_thread related). {counter} is one of the counters in mutex profiling counters.</p>
<p>stats.mutexes.prof.{counter} (<b>counter specific type</b>) r- [<b>--enable-stats</b>]</p>
<p>Statistics on <i>prof</i> mutex (global scope; profiling related). {counter} is one of the counters in mutex profiling counters.</p>
<p>stats.mutexes.prof_thds_data.{counter} (<b>counter specific type</b>) r- [<b>--enable-stats</b>]</p>
<p>Statistics on <i>prof</i> threads data mutex (global scope; profiling related). {counter} is one of the counters in mutex profiling counters.</p>
<p>stats.mutexes.prof_dump.{counter} (<b>counter specific type</b>) r- [<b>--enable-stats</b>]</p>
<p>Statistics on <i>prof</i> dumping mutex (global scope; profiling related). {counter} is one of the counters in mutex profiling counters.</p>
<p>stats.mutexes.reset (<b>void</b>) -- [<b>--enable-stats</b>]</p>
<p>Reset all mutex profile statistics, including global mutexes, arena mutexes and bin mutexes.</p>
<p>stats.arenas.&lt;i&gt;.dss (<b>const char *</b>) r-</p>
<p>dss (<b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2)) allocation precedence as related to <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) allocation. See opt.dss for details.</p>
<p>stats.arenas.&lt;i&gt;.dirty_decay_ms (<b>ssize_t</b>) r-</p>
<p>Approximate time in milliseconds from the creation of a set of unused dirty pages until an equivalent set of unused dirty pages is purged and/or reused. See opt.dirty_decay_ms for details.</p>
<p>stats.arenas.&lt;i&gt;.muzzy_decay_ms (<b>ssize_t</b>) r-</p>
<p>Approximate time in milliseconds from the creation of a set of unused muzzy pages until an equivalent set of unused muzzy pages is purged and/or reused. See opt.muzzy_decay_ms for details.</p>
<p>stats.arenas.&lt;i&gt;.nthreads (<b>unsigned</b>) r-</p>
<p>Number of threads currently assigned to arena.</p>
<p>stats.arenas.&lt;i&gt;.uptime (<b>uint64_t</b>) r-</p>
<p>Time elapsed (in nanoseconds) since the arena was created. If &lt;i&gt; equals <b>0</b> or <b>MALLCTL_ARENAS_ALL</b>, this is the uptime since malloc initialization.</p>
<p>stats.arenas.&lt;i&gt;.pactive (<b>size_t</b>) r-</p>
<p>Number of pages in active extents.</p>
<p>stats.arenas.&lt;i&gt;.pdirty (<b>size_t</b>) r-</p>
<p>Number of pages within unused extents that are potentially dirty, and for which madvise() or similar has not been called. See opt.dirty_decay_ms for a description of dirty pages.</p>
<p>stats.arenas.&lt;i&gt;.pmuzzy (<b>size_t</b>) r-</p>
<p>Number of pages within unused extents that are muzzy. See opt.muzzy_decay_ms for a description of muzzy pages.</p>
<p>stats.arenas.&lt;i&gt;.mapped (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Number of mapped bytes.</p>
<p>stats.arenas.&lt;i&gt;.retained (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Number of retained bytes. See stats.retained for details.</p>
<p>stats.arenas.&lt;i&gt;.extent_avail (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Number of allocated (but unused) extent structs in this arena.</p>
<p>stats.arenas.&lt;i&gt;.base (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Number of bytes dedicated to bootstrap-sensitive allocator metadata structures.</p>
<p>stats.arenas.&lt;i&gt;.internal (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Number of bytes dedicated to internal allocations. Internal allocations differ from application-originated allocations in that they are for internal use, and that they are omitted from heap profiles.</p>
<p>stats.arenas.&lt;i&gt;.metadata_thp (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Number of transparent huge pages (THP) used for metadata. See opt.metadata_thp for details.</p>
<p>stats.arenas.&lt;i&gt;.resident (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Maximum number of bytes in physically resident data pages mapped by the arena, comprising all pages dedicated to allocator metadata, pages backing active allocations, and unused dirty pages. This is a maximum rather than precise because pages may not actually be physically resident if they correspond to demand-zeroed virtual memory that has not yet been touched. This is a multiple of the page size.</p>
<p>stats.arenas.&lt;i&gt;.dirty_npurge (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Number of dirty page purge sweeps performed.</p>
<p>stats.arenas.&lt;i&gt;.dirty_nmadvise (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Number of madvise() or similar calls made to purge dirty pages.</p>
<p>stats.arenas.&lt;i&gt;.dirty_purged (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Number of dirty pages purged.</p>
<p>stats.arenas.&lt;i&gt;.muzzy_npurge (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Number of muzzy page purge sweeps performed.</p>
<p>stats.arenas.&lt;i&gt;.muzzy_nmadvise (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Number of madvise() or similar calls made to purge muzzy pages.</p>
<p>stats.arenas.&lt;i&gt;.muzzy_purged (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Number of muzzy pages purged.</p>
<p>stats.arenas.&lt;i&gt;.small.allocated (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Number of bytes currently allocated by small objects.</p>
<p>stats.arenas.&lt;i&gt;.small.nmalloc (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Cumulative number of times a small allocation was requested from the arena's bins, whether to fill the relevant tcache if opt.tcache is enabled, or to directly satisfy an allocation request otherwise.</p>
<p>stats.arenas.&lt;i&gt;.small.ndalloc (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Cumulative number of times a small allocation was returned to the arena's bins, whether to flush the relevant tcache if opt.tcache is enabled, or to directly deallocate an allocation otherwise.</p>
<p>stats.arenas.&lt;i&gt;.small.nrequests (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Cumulative number of allocation requests satisfied by all bin size classes.</p>
<p>stats.arenas.&lt;i&gt;.small.nfills (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Cumulative number of tcache fills by all small size classes.</p>
<p>stats.arenas.&lt;i&gt;.small.nflushes (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Cumulative number of tcache flushes by all small size classes.</p>
<p>stats.arenas.&lt;i&gt;.large.allocated (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Number of bytes currently allocated by large objects.</p>
<p>stats.arenas.&lt;i&gt;.large.nmalloc (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Cumulative number of times a large extent was allocated from the arena, whether to fill the relevant tcache if opt.tcache is enabled and the size class is within the range being cached, or to directly satisfy an allocation request otherwise.</p>
<p>stats.arenas.&lt;i&gt;.large.ndalloc (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Cumulative number of times a large extent was returned to the arena, whether to flush the relevant tcache if opt.tcache is enabled and the size class is within the range being cached, or to directly deallocate an allocation otherwise.</p>
<p>stats.arenas.&lt;i&gt;.large.nrequests (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Cumulative number of allocation requests satisfied by all large size classes.</p>
<p>stats.arenas.&lt;i&gt;.large.nfills (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Cumulative number of tcache fills by all large size classes.</p>
<p>stats.arenas.&lt;i&gt;.large.nflushes (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Cumulative number of tcache flushes by all large size classes.</p>
<p>stats.arenas.&lt;i&gt;.bins.&lt;j&gt;.nmalloc (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Cumulative number of times a bin region of the corresponding size class was allocated from the arena, whether to fill the relevant tcache if opt.tcache is enabled, or to directly satisfy an allocation request otherwise.</p>
<p>stats.arenas.&lt;i&gt;.bins.&lt;j&gt;.ndalloc (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Cumulative number of times a bin region of the corresponding size class was returned to the arena, whether to flush the relevant tcache if opt.tcache is enabled, or to directly deallocate an allocation otherwise.</p>
<p>stats.arenas.&lt;i&gt;.bins.&lt;j&gt;.nrequests (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Cumulative number of allocation requests satisfied by bin regions of the corresponding size class.</p>
<p>stats.arenas.&lt;i&gt;.bins.&lt;j&gt;.curregs (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Current number of regions for this size class.</p>
<p>stats.arenas.&lt;i&gt;.bins.&lt;j&gt;.nfills (<b>uint64_t</b>) r-</p>
<p>Cumulative number of tcache fills.</p>
<p>stats.arenas.&lt;i&gt;.bins.&lt;j&gt;.nflushes (<b>uint64_t</b>) r-</p>
<p>Cumulative number of tcache flushes.</p>
<p>stats.arenas.&lt;i&gt;.bins.&lt;j&gt;.nslabs (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Cumulative number of slabs created.</p>
<p>stats.arenas.&lt;i&gt;.bins.&lt;j&gt;.nreslabs (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Cumulative number of times the current slab from which to allocate changed.</p>
<p>stats.arenas.&lt;i&gt;.bins.&lt;j&gt;.curslabs (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Current number of slabs.</p>
<p>stats.arenas.&lt;i&gt;.bins.&lt;j&gt;.nonfull_slabs (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Current number of nonfull slabs.</p>
<p>stats.arenas.&lt;i&gt;.bins.&lt;j&gt;.mutex.{counter} (<b>counter specific type</b>) r- [<b>--enable-stats</b>]</p>
<p>Statistics on <i>arena.&lt;i&gt;.bins.&lt;j&gt;</i> mutex (arena bin scope; bin operation related). {counter} is one of the counters in mutex profiling counters.</p>
<p>stats.arenas.&lt;i&gt;.extents.&lt;j&gt;.n{extent_type} (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Number of extents of the given type in this arena in the bucket corresponding to page size index &lt;j&gt;. The extent type is one of dirty, muzzy, or retained.</p>
<p>stats.arenas.&lt;i&gt;.extents.&lt;j&gt;.{extent_type}_bytes (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Sum of the bytes managed by extents of the given type in this arena in the bucket corresponding to page size index &lt;j&gt;. The extent type is one of dirty, muzzy, or retained.</p>
<p>stats.arenas.&lt;i&gt;.lextents.&lt;j&gt;.nmalloc (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Cumulative number of times a large extent of the corresponding size class was allocated from the arena, whether to fill the relevant tcache if opt.tcache is enabled and the size class is within the range being cached, or to directly satisfy an allocation request otherwise.</p>
<p>stats.arenas.&lt;i&gt;.lextents.&lt;j&gt;.ndalloc (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Cumulative number of times a large extent of the corresponding size class was returned to the arena, whether to flush the relevant tcache if opt.tcache is enabled and the size class is within the range being cached, or to directly deallocate an allocation otherwise.</p>
<p>stats.arenas.&lt;i&gt;.lextents.&lt;j&gt;.nrequests (<b>uint64_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Cumulative number of allocation requests satisfied by large extents of the corresponding size class.</p>
<p>stats.arenas.&lt;i&gt;.lextents.&lt;j&gt;.curlextents (<b>size_t</b>) r- [<b>--enable-stats</b>]</p>
<p>Current number of large allocations for this size class.</p>
<p>stats.arenas.&lt;i&gt;.mutexes.large.{counter} (<b>counter specific type</b>) r- [<b>--enable-stats</b>]</p>
<p>Statistics on <i>arena.&lt;i&gt;.large</i> mutex (arena scope; large allocation related). {counter} is one of the counters in mutex profiling counters.</p>
<p>stats.arenas.&lt;i&gt;.mutexes.extent_avail.{counter} (<b>counter specific type</b>) r- [<b>--enable-stats</b>]</p>
<p>Statistics on <i>arena.&lt;i&gt;.extent_avail </i> mutex (arena scope; extent avail related). {counter} is one of the counters in mutex profiling counters.</p>
<p>stats.arenas.&lt;i&gt;.mutexes.extents_dirty.{counter} (<b>counter specific type</b>) r- [<b>--enable-stats</b>]</p>
<p>Statistics on <i>arena.&lt;i&gt;.extents_dirty </i> mutex (arena scope; dirty extents related). {counter} is one of the counters in mutex profiling counters.</p>
<p>stats.arenas.&lt;i&gt;.mutexes.extents_muzzy.{counter} (<b>counter specific type</b>) r- [<b>--enable-stats</b>]</p>
<p>Statistics on <i>arena.&lt;i&gt;.extents_muzzy </i> mutex (arena scope; muzzy extents related). {counter} is one of the counters in mutex profiling counters.</p>
<p>stats.arenas.&lt;i&gt;.mutexes.extents_retained.{counter} (<b>counter specific type</b>) r- [<b>--enable-stats</b>]</p>
<p>Statistics on <i>arena.&lt;i&gt;.extents_retained </i> mutex (arena scope; retained extents related). {counter} is one of the counters in mutex profiling counters.</p>
<p>stats.arenas.&lt;i&gt;.mutexes.decay_dirty.{counter} (<b>counter specific type</b>) r- [<b>--enable-stats</b>]</p>
<p>Statistics on <i>arena.&lt;i&gt;.decay_dirty </i> mutex (arena scope; decay for dirty pages related). {counter} is one of the counters in mutex profiling counters.</p>
<p>stats.arenas.&lt;i&gt;.mutexes.decay_muzzy.{counter} (<b>counter specific type</b>) r- [<b>--enable-stats</b>]</p>
<p>Statistics on <i>arena.&lt;i&gt;.decay_muzzy </i> mutex (arena scope; decay for muzzy pages related). {counter} is one of the counters in mutex profiling counters.</p>
<p>stats.arenas.&lt;i&gt;.mutexes.base.{counter} (<b>counter specific type</b>) r- [<b>--enable-stats</b>]</p>
<p>Statistics on <i>arena.&lt;i&gt;.base</i> mutex (arena scope; base allocator related). {counter} is one of the counters in mutex profiling counters.</p>
<p>stats.arenas.&lt;i&gt;.mutexes.tcache_list.{counter} (<b>counter specific type</b>) r- [<b>--enable-stats</b>]</p>
<p>Statistics on <i>arena.&lt;i&gt;.tcache_list</i> mutex (arena scope; tcache to arena association related). This mutex is expected to be accessed less often. {counter} is one of the counters in mutex profiling counters.</p> <h2>HEAP PROFILE FORMAT</h2>
<p>Although the heap profiling functionality was originally designed to be compatible with the <b>pprof</b> command that is developed as part of the <b>gperftools package</b>[3], the addition of per thread heap profiling functionality required a different heap profile format. The <b>jeprof</b> command is derived from <b>pprof</b>, with enhancements to support the heap profile format described here.</p>
<p>In the following hypothetical heap profile, <b>[...]</b> indicates elision for the sake of compactness.</p>
 <pre>heap_v2/524288
  t*: 28106: 56637512 [0: 0]
  [...]
  t3: 352: 16777344 [0: 0]
  [...]
  t99: 17754: 29341640 [0: 0]
  [...]
@ 0x5f86da8 0x5f5a1dc [...] 0x29e4d4e 0xa200316 0xabb2988 [...]
  t*: 13: 6688 [0: 0]
  t3: 12: 6496 [0: 0]
  t99: 1: 192 [0: 0]
[...]
MAPPED_LIBRARIES:
[...]</pre> <p>The following matches the above heap profile, but most tokens are replaced with <b>&lt;description&gt;</b> to indicate descriptions of the corresponding fields.</p>
 <pre>&lt;heap_profile_format_version&gt;/&lt;mean_sample_interval&gt;
  &lt;aggregate&gt;: &lt;curobjs&gt;: &lt;curbytes&gt; [&lt;cumobjs&gt;: &lt;cumbytes&gt;]
  [...]
  &lt;thread_3_aggregate&gt;: &lt;curobjs&gt;: &lt;curbytes&gt; [&lt;cumobjs&gt;: &lt;cumbytes&gt;]
  [...]
  &lt;thread_99_aggregate&gt;: &lt;curobjs&gt;: &lt;curbytes&gt; [&lt;cumobjs&gt;: &lt;cumbytes&gt;]
  [...]
@ &lt;top_frame&gt; &lt;frame&gt; [...] &lt;frame&gt; &lt;frame&gt; &lt;frame&gt; [...]
  &lt;backtrace_aggregate&gt;: &lt;curobjs&gt;: &lt;curbytes&gt; [&lt;cumobjs&gt;: &lt;cumbytes&gt;]
  &lt;backtrace_thread_3&gt;: &lt;curobjs&gt;: &lt;curbytes&gt; [&lt;cumobjs&gt;: &lt;cumbytes&gt;]
  &lt;backtrace_thread_99&gt;: &lt;curobjs&gt;: &lt;curbytes&gt; [&lt;cumobjs&gt;: &lt;cumbytes&gt;]
[...]
MAPPED_LIBRARIES:
&lt;/proc/&lt;pid&gt;/maps&gt;</pre> <h2>DEBUGGING MALLOC PROBLEMS</h2>
<p>When debugging, it is a good idea to configure/build jemalloc with the <b>--enable-debug</b> and <b>--enable-fill</b> options, and recompile the program with suitable options and symbols for debugger support. When so configured, jemalloc incorporates a wide variety of run-time assertions that catch application errors such as double-free, write-after-free, etc.</p>
<p>Programs often accidentally depend on “uninitialized” memory actually being filled with zero bytes. Junk filling (see the opt.junk option) tends to expose such bugs in the form of obviously incorrect results and/or coredumps. Conversely, zero filling (see the opt.zero option) eliminates the symptoms of such bugs. Between these two options, it is usually possible to quickly detect, diagnose, and eliminate such bugs.</p>
<p>This implementation does not provide much detail about the problems it detects, because the performance impact for storing such information would be prohibitive.</p> <h2>DIAGNOSTIC MESSAGES</h2>
<p>If any of the memory allocation/deallocation functions detect an error or warning condition, a message will be printed to file descriptor <b>STDERR_FILENO</b>. Errors will result in the process dumping core. If the opt.abort option is set, most warnings are treated as errors.</p>
<p>The <i>malloc_message</i> variable allows the programmer to override the function which emits the text strings forming the errors and warnings if for some reason the <b>STDERR_FILENO</b> file descriptor is not suitable for this. malloc_message() takes the <i>cbopaque</i> pointer argument that is <b>NULL</b> unless overridden by the arguments in a call to malloc_stats_print(), followed by a string pointer. Please note that doing anything which tries to allocate memory in this function is likely to result in a crash or deadlock.</p>
<p>All messages are prefixed by “&lt;jemalloc&gt;: ”.</p> <h2>RETURN VALUES</h2> <h3>Standard API</h3>
<p>The malloc() and calloc() functions return a pointer to the allocated memory if successful; otherwise a <b>NULL</b> pointer is returned and <i>errno</i> is set to ENOMEM.</p>
<p>The posix_memalign() function returns the value 0 if successful; otherwise it returns an error value. The posix_memalign() function will fail if:</p>
<p>EINVAL</p>
<p>The <i>alignment</i> parameter is not a power of 2 at least as large as sizeof(<b>void *</b>).</p>
<p>ENOMEM</p>
<p>Memory allocation error.</p>
<p>The aligned_alloc() function returns a pointer to the allocated memory if successful; otherwise a <b>NULL</b> pointer is returned and <i>errno</i> is set. The aligned_alloc() function will fail if:</p>
<p>EINVAL</p>
<p>The <i>alignment</i> parameter is not a power of 2.</p>
<p>ENOMEM</p>
<p>Memory allocation error.</p>
<p>The realloc() function returns a pointer, possibly identical to <i>ptr</i>, to the allocated memory if successful; otherwise a <b>NULL</b> pointer is returned, and <i>errno</i> is set to ENOMEM if the error was the result of an allocation failure. The realloc() function always leaves the original buffer intact when an error occurs.</p>
<p>The free() function returns no value.</p> <h3>Non-standard API</h3>
<p>The mallocx() and rallocx() functions return a pointer to the allocated memory if successful; otherwise a <b>NULL</b> pointer is returned to indicate insufficient contiguous memory was available to service the allocation request.</p>
<p>The xallocx() function returns the real size of the resulting resized allocation pointed to by <i>ptr</i>, which is a value less than <i>size</i> if the allocation could not be adequately grown in place.</p>
<p>The sallocx() function returns the real size of the allocation pointed to by <i>ptr</i>.</p>
<p>The nallocx() returns the real size that would result from a successful equivalent mallocx() function call, or zero if insufficient memory is available to perform the size computation.</p>
<p>The mallctl(), mallctlnametomib(), and mallctlbymib() functions return 0 on success; otherwise they return an error value. The functions will fail if:</p>
<p>EINVAL</p>
<p><i>newp</i> is not <b>NULL</b>, and <i>newlen</i> is too large or too small. Alternatively, <i>*oldlenp</i> is too large or too small; when it happens, except for a very few cases explicitly documented otherwise, as much data as possible are read despite the error, with the amount of data read being recorded in <i>*oldlenp</i>.</p>
<p>ENOENT</p>
<p><i>name</i> or <i>mib</i> specifies an unknown/invalid value.</p>
<p>EPERM</p>
<p>Attempt to read or write void value, or attempt to write read-only value.</p>
<p>EAGAIN</p>
<p>A memory allocation failure occurred.</p>
<p>EFAULT</p>
<p>An interface with side effects failed in some way not directly related to mallctl*() read/write processing.</p>
<p>The malloc_usable_size() function returns the usable size of the allocation pointed to by <i>ptr</i>.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variable affects the execution of the allocation functions:</p>
<p><b>MALLOC_CONF</b></p>
<p>If the environment variable <b>MALLOC_CONF</b> is set, the characters it contains will be interpreted as options.</p> <h2>EXAMPLES</h2>
<p>To dump core whenever a problem occurs:</p>
 <pre>ln -s 'abort:true' /etc/malloc.conf</pre> <p>To specify in the source that only one arena should be automatically created:</p>
 <pre>malloc_conf = &quot;narenas:1&quot;;</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-sbrk/">sbrk</a></b>(2), <b>utrace</b>(2), <b><a href="/docs/linux/man/3-alloca/">alloca</a></b>(3), <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3), <b>getpagesize</b>(3)</p> <h2>STANDARDS</h2>
<p>The malloc(), calloc(), realloc(), and free() functions conform to ISO/IEC 9899:1990 (“ISO C90”).</p>
<p>The posix_memalign() function conforms to IEEE Std 1003.1-2001 (“POSIX.1”).</p> <h2>AUTHOR</h2>
<p><b>Jason Evans</b></p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>jemalloc website</dd>
</dl>
<p>http://jemalloc.net/</p>
<dl> 
<dt> 2.</dt> 
<dd>JSON format</dd>
</dl>
<p>http://www.json.org/</p>
<dl> 
<dt> 3.</dt> 
<dd>gperftools package</dd>
</dl>
<p>http://code.google.com/p/gperftools/</p>
