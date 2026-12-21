---
title: "pthread_getconcurrency(3)"
name: "pthread_getconcurrency"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_getconcurrency/"
description: "pthread_setconcurrency, pthread_getconcurrency – set/get the concurrency level"
---

<p>pthread_setconcurrency, pthread_getconcurrency – set/get the concurrency level</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_setconcurrency(int new_level);
int pthread_getconcurrency(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_setconcurrency</b>() function informs the implementation of the application's desired concurrency level, specified in <i>new_level</i>. The implementation takes this only as a hint: POSIX.1 does not specify the level of concurrency that should be provided as a result of calling <b>pthread_setconcurrency</b>().</p>
<p>Specifying <i>new_level</i> as 0 instructs the implementation to manage the concurrency level as it deems appropriate.</p>
<p><b>pthread_getconcurrency</b>() returns the current value of the concurrency level for this process.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pthread_setconcurrency</b>() returns 0; on error, it returns a nonzero error number.</p>
<p><b>pthread_getconcurrency</b>() always succeeds, returning the concurrency level set by a previous call to <b>pthread_setconcurrency</b>(), or 0, if <b>pthread_setconcurrency</b>() has not previously been called.</p> <h2>ERRORS</h2>
<p><b>pthread_setconcurrency</b>() can fail with the following error:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>new_level</i> is negative.</dd>
</dl>
<p>POSIX.1 also documents an <b>EAGAIN</b> error (&quot;the value specified by <i>new_level</i> would cause a system resource to be exceeded&quot;).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_setconcurrency (), pthread_getconcurrency ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. POSIX.1-2001.</p> <h2>NOTES</h2>
<p>The default concurrency level is 0.</p>
<p>Concurrency levels are meaningful only for M:N threading implementations, where at any moment a subset of a process's set of user-level threads may be bound to a smaller number of kernel-scheduling entities. Setting the concurrency level allows the application to give the system a hint as to the number of kernel-scheduling entities that should be provided for efficient execution of the application.</p>
<p>Both LinuxThreads and NPTL are 1:1 threading implementations, so setting the concurrency level has no meaning. In other words, on Linux these functions merely exist for compatibility with other systems, and they have no effect on the execution of a program.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pthread_attr_setscope/">pthread_attr_setscope</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
