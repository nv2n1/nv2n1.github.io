---
title: "pthread_setschedprio(3)"
name: "pthread_setschedprio"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_setschedprio/"
description: "pthread_setschedprio – set scheduling priority of a thread"
---

<p>pthread_setschedprio – set scheduling priority of a thread</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_setschedprio(pthread_t thread, int prio);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_setschedprio</b>() function sets the scheduling priority of the thread <i>thread</i> to the value specified in <i>prio</i>. (By contrast <b><a href="/docs/linux/man/3-pthread_setschedparam/">pthread_setschedparam</a></b>(3) changes both the scheduling policy and priority of a thread.)</p> <h2>RETURN VALUE</h2>
<p>On success, this function returns 0; on error, it returns a nonzero error number. If <b>pthread_setschedprio</b>() fails, the scheduling priority of <i>thread</i> is not changed.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>prio</i> is not valid for the scheduling policy of the specified thread.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller does not have appropriate privileges to set the specified priority.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>No thread with the ID <i>thread</i> could be found.</dd>
</dl>
<p>POSIX.1 also documents an <b>ENOTSUP</b> (&quot;attempt was made to set the priority to an unsupported value&quot;) error for <b><a href="/docs/linux/man/3-pthread_setschedparam/">pthread_setschedparam</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_setschedprio ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.3.4. POSIX.1-2001.</p> <h2>NOTES</h2>
<p>For a description of the permissions required to, and the effect of, changing a thread's scheduling priority, and details of the permitted ranges for priorities in each scheduling policy, see <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2), <b><a href="/docs/linux/man/2-sched_get_priority_min/">sched_get_priority_min</a></b>(2), <b><a href="/docs/linux/man/3-pthread_attr_init/">pthread_attr_init</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setinheritsched/">pthread_attr_setinheritsched</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setschedparam/">pthread_attr_setschedparam</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setschedpolicy/">pthread_attr_setschedpolicy</a></b>(3), <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), <b><a href="/docs/linux/man/3-pthread_self/">pthread_self</a></b>(3), <b><a href="/docs/linux/man/3-pthread_setschedparam/">pthread_setschedparam</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7), <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</p>
