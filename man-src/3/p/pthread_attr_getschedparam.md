---
title: "pthread_attr_getschedparam(3)"
name: "pthread_attr_getschedparam"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_attr_getschedparam/"
description: "pthread_attr_setschedparam, pthread_attr_getschedparam – set/get scheduling parameter attributes in thread attributes object"
---

<p>pthread_attr_setschedparam, pthread_attr_getschedparam – set/get scheduling parameter attributes in thread attributes object</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_attr_setschedparam(pthread_attr_t *restrict attr,
                              const struct sched_param *restrict param);
int pthread_attr_getschedparam(const pthread_attr_t *restrict attr,
                              struct sched_param *restrict param);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_attr_setschedparam</b>() function sets the scheduling parameter attributes of the thread attributes object referred to by <i>attr</i> to the values specified in the buffer pointed to by <i>param</i>. These attributes determine the scheduling parameters of a thread created using the thread attributes object <i>attr</i>.</p>
<p>The <b>pthread_attr_getschedparam</b>() returns the scheduling parameter attributes of the thread attributes object <i>attr</i> in the buffer pointed to by <i>param</i>.</p>
<p>Scheduling parameters are maintained in the following structure:</p>

<pre>struct sched_param {
    int sched_priority;     /* Scheduling priority */
};
</pre><p>As can be seen, only one scheduling parameter is supported. For details of the permitted ranges for scheduling priorities in each scheduling policy, see <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7).</p>
<p>In order for the parameter setting made by <b>pthread_attr_setschedparam</b>() to have effect when calling <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), the caller must use <b><a href="/docs/linux/man/3-pthread_attr_setinheritsched/">pthread_attr_setinheritsched</a></b>(3) to set the inherit-scheduler attribute of the attributes object <i>attr</i> to <b>PTHREAD_EXPLICIT_SCHED</b>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0; on error, they return a nonzero error number.</p> <h2>ERRORS</h2>
<p><b>pthread_attr_setschedparam</b>() can fail with the following error:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The priority specified in <i>param</i> does not make sense for the current scheduling policy of <i>attr</i>.</dd>
</dl>
<p>POSIX.1 also documents an <b>ENOTSUP</b> error for <b>pthread_attr_setschedparam</b>(). This value is never returned on Linux (but portable and future-proof applications should nevertheless handle this error return value).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_attr_setschedparam (), pthread_attr_getschedparam ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001. glibc 2.0.</p> <h2>NOTES</h2>
<p>See <b><a href="/docs/linux/man/3-pthread_attr_setschedpolicy/">pthread_attr_setschedpolicy</a></b>(3) for a list of the thread scheduling policies supported on Linux.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/3-pthread_setschedparam/">pthread_setschedparam</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-sched_get_priority_min/">sched_get_priority_min</a></b>(2), <b><a href="/docs/linux/man/3-pthread_attr_init/">pthread_attr_init</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setinheritsched/">pthread_attr_setinheritsched</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setschedpolicy/">pthread_attr_setschedpolicy</a></b>(3), <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), <b><a href="/docs/linux/man/3-pthread_setschedparam/">pthread_setschedparam</a></b>(3), <b><a href="/docs/linux/man/3-pthread_setschedprio/">pthread_setschedprio</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7), <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</p>
