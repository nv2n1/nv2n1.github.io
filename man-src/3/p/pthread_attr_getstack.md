---
title: "pthread_attr_getstack(3)"
name: "pthread_attr_getstack"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_attr_getstack/"
description: "pthread_attr_setstack, pthread_attr_getstack – set/get stack attributes in thread attributes object"
---

<p>pthread_attr_setstack, pthread_attr_getstack – set/get stack attributes in thread attributes object</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_attr_setstack(size_t stacksize;
                          pthread_attr_t *attr,
                          void stackaddr[stacksize],
                          size_t stacksize);
int pthread_attr_getstack(const pthread_attr_t *restrict attr,
                          void **restrict stackaddr,
                          size_t *restrict stacksize);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>pthread_attr_getstack(), pthread_attr_setstack():</p><pre><code>    _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_attr_setstack</b>() function sets the stack address and stack size attributes of the thread attributes object referred to by <i>attr</i> to the values specified in <i>stackaddr</i> and <i>stacksize</i>, respectively. These attributes specify the location and size of the stack that should be used by a thread that is created using the thread attributes object <i>attr</i>.</p>
<p><i>stackaddr</i> should point to the lowest addressable byte of a buffer of <i>stacksize</i> bytes that was allocated by the caller. The pages of the allocated buffer should be both readable and writable.</p>
<p>The <b>pthread_attr_getstack</b>() function returns the stack address and stack size attributes of the thread attributes object referred to by <i>attr</i> in the buffers pointed to by <i>stackaddr</i> and <i>stacksize</i>, respectively.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0; on error, they return a nonzero error number.</p> <h2>ERRORS</h2>
<p><b>pthread_attr_setstack</b>() can fail with the following error:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>stacksize</i> is less than <b>PTHREAD_STACK_MIN</b> (16384) bytes. On some systems, this error may also occur if <i>stackaddr</i> or <i>stackaddr + stacksize</i> is not suitably aligned.</dd>
</dl>
<p>POSIX.1 also documents an <b>EACCES</b> error if the stack area described by <i>stackaddr</i> and <i>stacksize</i> is not both readable and writable by the caller.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_attr_setstack (), pthread_attr_getstack ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.2. POSIX.1-2001.</p> <h2>NOTES</h2>
<p>These functions are provided for applications that must ensure that a thread's stack is placed in a particular location. For most applications, this is not necessary, and the use of these functions should be avoided. (Use <b><a href="/docs/linux/man/3-pthread_attr_setstacksize/">pthread_attr_setstacksize</a></b>(3) if an application simply requires a stack size other than the default.)</p>
<p>When an application employs <b>pthread_attr_setstack</b>(), it takes over the responsibility of allocating the stack. Any guard size value that was set using <b><a href="/docs/linux/man/3-pthread_attr_setguardsize/">pthread_attr_setguardsize</a></b>(3) is ignored. If deemed necessary, it is the application's responsibility to allocate a guard area (one or more pages protected against reading and writing) to handle the possibility of stack overflow.</p>
<p>The address specified in <i>stackaddr</i> should be suitably aligned: for full portability, align it on a page boundary (<i>sysconf(_SC_PAGESIZE)</i>). <b><a href="/docs/linux/man/3-posix_memalign/">posix_memalign</a></b>(3) may be useful for allocation. Probably, <i>stacksize</i> should also be a multiple of the system page size.</p>
<p>If <i>attr</i> is used to create multiple threads, then the caller must change the stack address attribute between calls to <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3); otherwise, the threads will attempt to use the same memory area for their stacks, and chaos will ensue.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/3-pthread_attr_init/">pthread_attr_init</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-mprotect/">mprotect</a></b>(2), <b><a href="/docs/linux/man/3-posix_memalign/">posix_memalign</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_init/">pthread_attr_init</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setguardsize/">pthread_attr_setguardsize</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setstackaddr/">pthread_attr_setstackaddr</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setstacksize/">pthread_attr_setstacksize</a></b>(3), <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
