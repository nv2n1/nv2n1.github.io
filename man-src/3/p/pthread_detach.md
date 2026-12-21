---
title: "pthread_detach(3)"
name: "pthread_detach"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_detach/"
description: "pthread_detach – detach a thread"
---

<p>pthread_detach – detach a thread</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_detach(pthread_t thread);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_detach</b>() function marks the thread identified by <i>thread</i> as detached. When a detached thread terminates, its resources are automatically released back to the system without the need for another thread to join with the terminated thread.</p>
<p>Attempting to detach an already detached thread results in unspecified behavior.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pthread_detach</b>() returns 0; on error, it returns an error number.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>thread</i> is not a joinable thread.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>No thread with the ID <i>thread</i> could be found.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_detach ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>Once a thread has been detached, it can't be joined with <b><a href="/docs/linux/man/3-pthread_join/">pthread_join</a></b>(3) or be made joinable again.</p>
<p>A new thread can be created in a detached state using <b><a href="/docs/linux/man/3-pthread_attr_setdetachstate/">pthread_attr_setdetachstate</a></b>(3) to set the detached attribute of the <i>attr</i> argument of <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3).</p>
<p>The detached attribute merely determines the behavior of the system when the thread terminates; it does not prevent the thread from being terminated if the process terminates using <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3) (or equivalently, if the main thread returns).</p>
<p>Either <b><a href="/docs/linux/man/3-pthread_join/">pthread_join</a></b>(3) or <b>pthread_detach</b>() should be called for each thread that an application creates, so that system resources for the thread can be released. (But note that the resources of any threads for which one of these actions has not been done will be freed when the process terminates.)</p> <h2>EXAMPLES</h2>
<p>The following statement detaches the calling thread:</p>

<pre>pthread_detach(pthread_self());
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pthread_attr_setdetachstate/">pthread_attr_setdetachstate</a></b>(3), <b><a href="/docs/linux/man/3-pthread_cancel/">pthread_cancel</a></b>(3), <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), <b><a href="/docs/linux/man/3-pthread_exit/">pthread_exit</a></b>(3), <b><a href="/docs/linux/man/3-pthread_join/">pthread_join</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
