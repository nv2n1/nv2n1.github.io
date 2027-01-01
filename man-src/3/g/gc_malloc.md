---
title: "gc_malloc(3)"
name: "gc_malloc"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gc_malloc/"
description: "GC_malloc, GC_malloc_atomic, GC_free, GC_realloc, GC_enable_incremental, GC_register_finalizer, GC_malloc_ignore_off_page, GC_malloc_atomic_ignore_off_page, GC_set_warn_proc – Garbage collecting malloc replacement"
---

<p>GC_malloc, GC_malloc_atomic, GC_free, GC_realloc, GC_enable_incremental, GC_register_finalizer, GC_malloc_ignore_off_page, GC_malloc_atomic_ignore_off_page, GC_set_warn_proc – Garbage collecting malloc replacement</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gc/gc.h&gt;
void * GC_malloc(size_t size);
void * GC_malloc_atomic(size_t size);
void GC_free(void *ptr);
void * GC_realloc(void *ptr, size_t size);
void GC_enable_incremental(void);
void * GC_malloc_ignore_off_page(size_t size);
void * GC_malloc_atomic_ignore_off_page(size_t size);
void GC_set_warn_proc(void (*proc)(char *, GC_word));</code></pre><p>cc ... -lgc</p><h2>DESCRIPTION</h2>
<p><i>GC_malloc</i> and <i>GC_free</i> are plug-in replacements for standard malloc and free. However, <i>GC_malloc</i> will attempt to reclaim inaccessible space automatically by invoking a conservative garbage collector at appropriate points. The collector traverses all data structures accessible by following pointers from the machines registers, stack(s), data, and bss segments. Inaccessible structures will be reclaimed. A machine word is considered to be a valid pointer if it is an address inside an object allocated by <i>GC_malloc</i> or friends.</p>
<p>In most cases it is preferable to call the macros GC_MALLOC, GC_FREE, etc. instead of calling GC_malloc and friends directly. This allows debugging versions of the routines to be substituted by defining GC_DEBUG before including gc.h.</p>
<p>See the documentation in the include files gc_cpp.h and gc_allocator.h, as well as the gcinterface.md file in the distribution, for an alternate, C++ specific interface to the garbage collector. Note that C++ programs generally need to be careful to ensure that all allocated memory (whether via new, malloc, or STL allocators) that may point to garbage collected memory is either itself garbage collected, or at least traced by the collector.</p>
<p>Unlike the standard implementations of malloc, <i>GC_malloc</i> clears the newly allocated storage. <i>GC_malloc_atomic</i> does not. Furthermore, it informs the collector that the resulting object will never contain any pointers, and should therefore not be scanned by the collector.</p>
<p><i>GC_free</i> can be used to deallocate objects, but its use is optional, and generally discouraged. <i>GC_realloc</i> has the standard realloc semantics. It preserves pointer-free-ness. <i>GC_register_finalizer</i> allows for registration of functions that are invoked when an object becomes inaccessible.</p>
<p>The garbage collector tries to avoid allocating memory at locations that already appear to be referenced before allocation. (Such apparent ``pointers'' are usually large integers and the like that just happen to look like an address.) This may make it hard to allocate very large objects. An attempt to do so may generate a warning.</p>
<p><i>GC_malloc_ignore_off_page</i> and <i>GC_malloc_atomic_ignore_off_page</i> inform the collector that the client code will always maintain a pointer to near the beginning (i.e. within the first heap block) of the object, and that pointers beyond that can be ignored by the collector. This makes it much easier for the collector to place large objects. These are recommended for large object allocation. (Objects expected to be &gt; ~100 KB should be allocated this way.)</p>
<p>It is also possible to use the collector to find storage leaks in programs destined to be run with standard malloc/free. The collector can be compiled for thread-safe operation. Unlike standard malloc, it is safe to call malloc after a previous malloc call was interrupted by a signal, provided the original malloc call is not resumed.</p>
<p>The collector may, on rare occasion, produce warning messages. On UNIX machines these appear on stderr. Warning messages can be filtered, redirected, or ignored with <i>GC_set_warn_proc</i> This is recommended for production code. See gc.h for details.</p>
<p>Fully portable code should call <i>GC_INIT</i> from the primordial thread of the main program before making any other GC calls. On most platforms this does nothing and the collector is initialized on first use. On a few platforms explicit initialization is necessary. And it can never hurt.</p>
<p>Debugging versions of many of the above routines are provided as macros. Their names are identical to the above, but consist of all capital letters. If GC_DEBUG is defined before gc.h is included, these routines do additional checking, and allow the leak detecting version of the collector to produce slightly more useful output. Without GC_DEBUG defined, they behave exactly like the lower-case versions.</p>
<p>On some machines, collection will be performed incrementally after a call to <i>GC_enable_incremental.</i> This may temporarily write protect pages in the heap. See the README file for more information on how this interacts with system calls that write to the heap.</p>
<p>Other facilities not discussed here include limited facilities to support incremental collection on machines without appropriate VM support, provisions for providing more explicit object layout information to the garbage collector, more direct support for ``weak'' pointers, support for ``abortable'' garbage collections during idle time, etc.</p> <h2>SEE ALSO</h2>
<p>The README and gc.h files in the distribution. More detailed definitions of the functions exported by the collector are given there. (The above list is not complete.)</p>
<p>The web site at http://www.hboehm.info/gc/ (or https://github.com/bdwgc/bdwgc/).</p>
<p>Boehm, H., and M. Weiser, &quot;Garbage Collection in an Uncooperative Environment&quot;, &quot;Software Practice &amp; Experience&quot;, September 1988, pp. 807-820.</p>
<p>The <a href="/docs/linux/man/3-malloc/">malloc</a>(3) man page.</p> <h2>AUTHOR</h2>
<p>Hans-J. Boehm (boehm@acm.org). Some of the code was written by others (see the AUTHORS file for the details), most notably by Alan Demers, and, recently, Ivan Maidanski.</p>
