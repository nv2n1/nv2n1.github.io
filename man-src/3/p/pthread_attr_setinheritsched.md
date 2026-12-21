---
title: "pthread_attr_setinheritsched(3)"
name: "pthread_attr_setinheritsched"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_attr_setinheritsched/"
description: "pthread_attr_setinheritsched, pthread_attr_getinheritsched – set/get inherit-scheduler attribute in thread attributes object"
---

<p>pthread_attr_setinheritsched, pthread_attr_getinheritsched – set/get inherit-scheduler attribute in thread attributes object</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_attr_setinheritsched(pthread_attr_t *attr,
                                 int inheritsched);
int pthread_attr_getinheritsched(const pthread_attr_t *restrict attr,
                                 int *restrict inheritsched);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_attr_setinheritsched</b>() function sets the inherit-scheduler attribute of the thread attributes object referred to by <i>attr</i> to the value specified in <i>inheritsched</i>. The inherit-scheduler attribute determines whether a thread created using the thread attributes object <i>attr</i> will inherit its scheduling attributes from the calling thread or whether it will take them from <i>attr</i>.</p>
<p>The following scheduling attributes are affected by the inherit-scheduler attribute: scheduling policy (<b><a href="/docs/linux/man/3-pthread_attr_setschedpolicy/">pthread_attr_setschedpolicy</a></b>(3)), scheduling priority (<b><a href="/docs/linux/man/3-pthread_attr_setschedparam/">pthread_attr_setschedparam</a></b>(3)), and contention scope (<b><a href="/docs/linux/man/3-pthread_attr_setscope/">pthread_attr_setscope</a></b>(3)).</p>
<p>The following values may be specified in <i>inheritsched</i>:</p>
<dl> 
<dt><b>PTHREAD_INHERIT_SCHED</b></dt> 
<dd>Threads that are created using <i>attr</i> inherit scheduling attributes from the creating thread; the scheduling attributes in <i>attr</i> are ignored.</dd> 
<dt><b>PTHREAD_EXPLICIT_SCHED</b></dt> 
<dd>Threads that are created using <i>attr</i> take their scheduling attributes from the values specified by the attributes object.</dd>
</dl>
<p>The default setting of the inherit-scheduler attribute in a newly initialized thread attributes object is <b>PTHREAD_INHERIT_SCHED</b>.</p>
<p>The <b>pthread_attr_getinheritsched</b>() returns the inherit-scheduler attribute of the thread attributes object <i>attr</i> in the buffer pointed to by <i>inheritsched</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0; on error, they return a nonzero error number.</p> <h2>ERRORS</h2>
<p><b>pthread_attr_setinheritsched</b>() can fail with the following error:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid value in <i>inheritsched</i>.</dd>
</dl>
<p>POSIX.1 also documents an optional <b>ENOTSUP</b> error (&quot;attempt was made to set the attribute to an unsupported value&quot;) for <b>pthread_attr_setinheritsched</b>().</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_attr_setinheritsched (), pthread_attr_getinheritsched ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.0. POSIX.1-2001.</p> <h2>BUGS</h2>
<p>As at glibc 2.8, if a thread attributes object is initialized using <b><a href="/docs/linux/man/3-pthread_attr_init/">pthread_attr_init</a></b>(3), then the scheduling policy of the attributes object is set to <b>SCHED_OTHER</b> and the scheduling priority is set to 0. However, if the inherit-scheduler attribute is then set to <b>PTHREAD_EXPLICIT_SCHED</b>, then a thread created using the attribute object wrongly inherits its scheduling attributes from the creating thread. This bug does not occur if either the scheduling policy or scheduling priority attribute is explicitly set in the thread attributes object before calling <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3).</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/3-pthread_setschedparam/">pthread_setschedparam</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pthread_attr_init/">pthread_attr_init</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setschedparam/">pthread_attr_setschedparam</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setschedpolicy/">pthread_attr_setschedpolicy</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setscope/">pthread_attr_setscope</a></b>(3), <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), <b><a href="/docs/linux/man/3-pthread_setschedparam/">pthread_setschedparam</a></b>(3), <b><a href="/docs/linux/man/3-pthread_setschedprio/">pthread_setschedprio</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7), <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</p>
