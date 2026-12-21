---
title: "pthread_attr_setstacksize(3)"
name: "pthread_attr_setstacksize"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_attr_setstacksize/"
description: "pthread_attr_setstacksize, pthread_attr_getstacksize – set/get stack size attribute in thread attributes object"
---

<p>pthread_attr_setstacksize, pthread_attr_getstacksize – set/get stack size attribute in thread attributes object</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_attr_setstacksize(pthread_attr_t *attr, size_t stacksize);
int pthread_attr_getstacksize(const pthread_attr_t *restrict attr,
                              size_t *restrict stacksize);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_attr_setstacksize</b>() function sets the stack size attribute of the thread attributes object referred to by <i>attr</i> to the value specified in <i>stacksize</i>.</p>
<p>The stack size attribute determines the minimum size (in bytes) that will be allocated for threads created using the thread attributes object <i>attr</i>.</p>
<p>The <b>pthread_attr_getstacksize</b>() function returns the stack size attribute of the thread attributes object referred to by <i>attr</i> in the buffer pointed to by <i>stacksize</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0; on error, they return a nonzero error number.</p> <h2>ERRORS</h2>
<p><b>pthread_attr_setstacksize</b>() can fail with the following error:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The stack size is less than <b>PTHREAD_STACK_MIN</b> (16384) bytes.</dd>
</dl>
<p>On some systems, <b>pthread_attr_setstacksize</b>() can fail with the error <b>EINVAL</b> if <i>stacksize</i> is not a multiple of the system page size.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_attr_setstacksize (), pthread_attr_getstacksize ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>These functions are provided since glibc 2.1.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2001, POSIX.1-2008.</p> <h2>NOTES</h2>
<p>For details on the default stack size of new threads, see <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3).</p>
<p>A thread's stack size is fixed at the time of thread creation. Only the main thread can dynamically grow its stack.</p>
<p>The <b><a href="/docs/linux/man/3-pthread_attr_setstack/">pthread_attr_setstack</a></b>(3) function allows an application to set both the size and location of a caller-allocated stack that is to be used by a thread.</p> <h2>BUGS</h2>
<p>As at glibc 2.8, if the specified <i>stacksize</i> is not a multiple of <b>STACK_ALIGN</b> (16 bytes on most architectures), it may be rounded <i>downward</i>, in violation of POSIX.1, which says that the allocated stack will be at least <i>stacksize</i> bytes.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2), <b><a href="/docs/linux/man/3-pthread_attr_init/">pthread_attr_init</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setguardsize/">pthread_attr_setguardsize</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setstack/">pthread_attr_setstack</a></b>(3), <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
