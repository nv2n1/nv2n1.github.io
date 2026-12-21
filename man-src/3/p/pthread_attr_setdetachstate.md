---
title: "pthread_attr_setdetachstate(3)"
name: "pthread_attr_setdetachstate"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_attr_setdetachstate/"
description: "pthread_attr_setdetachstate, pthread_attr_getdetachstate – set/get detach state attribute in thread attributes object"
---

<p>pthread_attr_setdetachstate, pthread_attr_getdetachstate – set/get detach state attribute in thread attributes object</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_attr_setdetachstate(pthread_attr_t *attr, int detachstate);
int pthread_attr_getdetachstate(const pthread_attr_t *attr,
                                int *detachstate);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_attr_setdetachstate</b>() function sets the detach state attribute of the thread attributes object referred to by <i>attr</i> to the value specified in <i>detachstate</i>. The detach state attribute determines whether a thread created using the thread attributes object <i>attr</i> will be created in a joinable or a detached state.</p>
<p>The following values may be specified in <i>detachstate</i>:</p>
<dl> 
<dt><b>PTHREAD_CREATE_DETACHED</b></dt> 
<dd>Threads that are created using <i>attr</i> will be created in a detached state.</dd> 
<dt><b>PTHREAD_CREATE_JOINABLE</b></dt> 
<dd>Threads that are created using <i>attr</i> will be created in a joinable state.</dd>
</dl>
<p>The default setting of the detach state attribute in a newly initialized thread attributes object is <b>PTHREAD_CREATE_JOINABLE</b>.</p>
<p>The <b>pthread_attr_getdetachstate</b>() returns the detach state attribute of the thread attributes object <i>attr</i> in the buffer pointed to by <i>detachstate</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0; on error, they return a nonzero error number.</p> <h2>ERRORS</h2>
<p><b>pthread_attr_setdetachstate</b>() can fail with the following error:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid value was specified in <i>detachstate</i>.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_attr_setdetachstate (), pthread_attr_getdetachstate ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>See <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3) for more details on detached and joinable threads.</p>
<p>A thread that is created in a joinable state should eventually either be joined using <b><a href="/docs/linux/man/3-pthread_join/">pthread_join</a></b>(3) or detached using <b><a href="/docs/linux/man/3-pthread_detach/">pthread_detach</a></b>(3); see <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3).</p>
<p>It is an error to specify the thread ID of a thread that was created in a detached state in a later call to <b><a href="/docs/linux/man/3-pthread_detach/">pthread_detach</a></b>(3) or <b><a href="/docs/linux/man/3-pthread_join/">pthread_join</a></b>(3).</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/3-pthread_attr_init/">pthread_attr_init</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pthread_attr_init/">pthread_attr_init</a></b>(3), <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), <b><a href="/docs/linux/man/3-pthread_detach/">pthread_detach</a></b>(3), <b><a href="/docs/linux/man/3-pthread_join/">pthread_join</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
