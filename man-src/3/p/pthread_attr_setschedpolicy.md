---
title: "pthread_attr_setschedpolicy(3)"
name: "pthread_attr_setschedpolicy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_attr_setschedpolicy/"
description: "pthread_attr_setschedpolicy, pthread_attr_getschedpolicy – set/get scheduling policy attribute in thread attributes object"
---

<p>pthread_attr_setschedpolicy, pthread_attr_getschedpolicy – set/get scheduling policy attribute in thread attributes object</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_attr_setschedpolicy(pthread_attr_t *attr, int policy);
int pthread_attr_getschedpolicy(const pthread_attr_t *restrict attr,
                                int *restrict policy);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_attr_setschedpolicy</b>() function sets the scheduling policy attribute of the thread attributes object referred to by <i>attr</i> to the value specified in <i>policy</i>. This attribute determines the scheduling policy of a thread created using the thread attributes object <i>attr</i>.</p>
<p>The supported values for <i>policy</i> are <b>SCHED_FIFO</b>, <b>SCHED_RR</b>, and <b>SCHED_OTHER</b>, with the semantics described in <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7).</p>
<p>The <b>pthread_attr_getschedpolicy</b>() returns the scheduling policy attribute of the thread attributes object <i>attr</i> in the buffer pointed to by <i>policy</i>.</p>
<p>In order for the policy setting made by <b>pthread_attr_setschedpolicy</b>() to have effect when calling <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), the caller must use <b><a href="/docs/linux/man/3-pthread_attr_setinheritsched/">pthread_attr_setinheritsched</a></b>(3) to set the inherit-scheduler attribute of the attributes object <i>attr</i> to <b>PTHREAD_EXPLICIT_SCHED</b>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0; on error, they return a nonzero error number.</p> <h2>ERRORS</h2>
<p><b>pthread_attr_setschedpolicy</b>() can fail with the following error:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid value in <i>policy</i>.</dd>
</dl>
<p>POSIX.1 also documents an optional <b>ENOTSUP</b> error (&quot;attempt was made to set the attribute to an unsupported value&quot;) for <b>pthread_attr_setschedpolicy</b>().</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_attr_setschedpolicy (), pthread_attr_getschedpolicy ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.0. POSIX.1-2001.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/3-pthread_setschedparam/">pthread_setschedparam</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pthread_attr_init/">pthread_attr_init</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setinheritsched/">pthread_attr_setinheritsched</a></b>(3), <b><a href="/docs/linux/man/3-pthread_attr_setschedparam/">pthread_attr_setschedparam</a></b>(3), <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), <b><a href="/docs/linux/man/3-pthread_setschedparam/">pthread_setschedparam</a></b>(3), <b><a href="/docs/linux/man/3-pthread_setschedprio/">pthread_setschedprio</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7), <b><a href="/docs/linux/man/7-sched/">sched</a></b>(7)</p>
