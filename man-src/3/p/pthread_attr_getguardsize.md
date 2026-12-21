---
title: "pthread_attr_getguardsize(3)"
name: "pthread_attr_getguardsize"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_attr_getguardsize/"
description: "pthread_attr_setguardsize, pthread_attr_getguardsize – set/get guard size attribute in thread attributes object"
---

<p>pthread_attr_setguardsize, pthread_attr_getguardsize – set/get guard size attribute in thread attributes object</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_attr_setguardsize(pthread_attr_t *attr, size_t guardsize);
int pthread_attr_getguardsize(const pthread_attr_t *restrict attr,
                              size_t *restrict guardsize);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_attr_setguardsize</b>() function sets the guard size attribute of the thread attributes object referred to by <i>attr</i> to the value specified in <i>guardsize</i>.</p>
<p>If <i>guardsize</i> is greater than 0, then for each new thread created using <i>attr</i> the system allocates an additional region of at least <i>guardsize</i> bytes at the end of the thread's stack to act as the guard area for the stack (but see BUGS).</p>
<p>If <i>guardsize</i> is 0, then new threads created with <i>attr</i> will not have a guard area.</p>
<p>The default guard size is the same as the system page size.</p>
<p>If the stack address attribute has been set in <i>attr</i> (using <b><a href="/docs/linux/man/3-pthread_attr_setstack/">pthread_attr_setstack</a></b>(3) or <b><a href="/docs/linux/man/3-pthread_attr_setstackaddr/">pthread_attr_setstackaddr</a></b>(3)), meaning that the caller is allocating the thread's stack, then the guard size attribute is ignored (i.e., no guard area is created by the system): it is the application's responsibility to handle stack overflow (perhaps by using <b><a href="/docs/linux/man/2-mprotect/">mprotect</a></b>(2) to manually define a guard area at the end of the stack that it has allocated).</p>
<p>The <b>pthread_attr_getguardsize</b>() function returns the guard size attribute of the thread attributes object referred to by <i>attr</i> in the buffer pointed to by <i>guardsize</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0; on error, they return a nonzero error number.</p> <h2>ERRORS</h2>
<p>POSIX.1 documents an <b>EINVAL</b> error if <i>attr</i> or <i>guardsize</i> is invalid. On Linux these functions always succeed (but portable and future-proof applications should nevertheless handle a possible error return).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_attr_setguardsize (), pthread_attr_getguardsize ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. POSIX.1-2001.</p> <h2>NOTES</h2>
<p>A guard area consists of virtual memory pages that are protected to prevent read and write access. If a thread overflows its stack into the guard area, then, on most hard architectures, it receives a <b>SIGSEGV</b> signal, thus notifying it of the overflow. Guard areas start on page boundaries, and the guard size is internally rounded up to the system page size when creating a thread. (Nevertheless, <b>pthread_attr_getguardsize</b>() returns the guard size that was set by <b>pthread_attr_setguardsize</b>().)</p>
<p>Setting a guard size of 0 may be useful to save memory in an application that creates many threads and knows that stack overflow can never occur.</p>
<p>Choosing a guard size larger than the default size may be necessary for detecting stack overflows if a thread allocates large data structures on the stack.</p> <h2>BUGS</h2>
<p>As at glibc 2.8, the NPTL threading implementation includes the guard area within the stack size allocation, rather than allocating extra space at the end of the stack, as POSIX.1 requires. (This can result in an <b>EINVAL</b> error from <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3) if the guard size value is too large, leaving no space for the actual stack.)</p>
<p>The obsolete LinuxThreads implementation did the right thing, allocating extra space at the end of the stack for the guard area.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/3-pthread_getattr_np/">pthread_getattr_np</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-mprotect/">mprotect</a></b>(2), <b><a href="/docs/linux/man/3-pthread_attr_init/">pthread_attr_init</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setstack/">pthread_attr_setstack</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setstacksize/">pthread_attr_setstacksize</a></b>(3), <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
