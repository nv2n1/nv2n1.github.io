---
title: "pthread_join(3)"
name: "pthread_join"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_join/"
description: "pthread_join – join with a terminated thread"
---

<p>pthread_join – join with a terminated thread</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_join(pthread_t thread, void **retval);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_join</b>() function waits for the thread specified by <i>thread</i> to terminate. If that thread has already terminated, then <b>pthread_join</b>() returns immediately. The thread specified by <i>thread</i> must be joinable.</p>
<p>If <i>retval</i> is not NULL, then <b>pthread_join</b>() copies the exit status of the target thread (i.e., the value that the target thread supplied to <b><a href="/docs/linux/man/3-pthread_exit/">pthread_exit</a></b>(3)) into the location pointed to by <i>retval</i>. If the target thread was canceled, then <b>PTHREAD_CANCELED</b> is placed in the location pointed to by <i>retval</i>.</p>
<p>If multiple threads simultaneously try to join with the same thread, the results are undefined. If the thread calling <b>pthread_join</b>() is canceled, then the target thread will remain joinable (i.e., it will not be detached).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pthread_join</b>() returns 0; on error, it returns an error number.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EDEADLK</b></dt> 
<dd>A deadlock was detected (e.g., two threads tried to join with each other); or <i>thread</i> specifies the calling thread.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>thread</i> is not a joinable thread.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Another thread is already waiting to join with this thread.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>No thread with the ID <i>thread</i> could be found.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_join ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>After a successful call to <b>pthread_join</b>(), the caller is guaranteed that the target thread has terminated. The caller may then choose to do any clean-up that is required after termination of the thread (e.g., freeing memory or other resources that were allocated to the target thread).</p>
<p>Joining with a thread that has previously been joined results in undefined behavior.</p>
<p>Failure to join with a thread that is joinable (i.e., one that is not detached), produces a &quot;zombie thread&quot;. Avoid doing this, since each zombie thread consumes some system resources, and when enough zombie threads have accumulated, it will no longer be possible to create new threads (or processes).</p>
<p>There is no pthreads analog of <i>waitpid(-1, &amp;status, 0)</i>, that is, &quot;join with any terminated thread&quot;. If you believe you need this functionality, you probably need to rethink your application design.</p>
<p>All of the threads in a process are peers: any thread can join with any other thread in the process.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pthread_cancel/">pthread_cancel</a></b>(3), <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), <b><a href="/docs/linux/man/3-pthread_detach/">pthread_detach</a></b>(3), <b><a href="/docs/linux/man/3-pthread_exit/">pthread_exit</a></b>(3), <b><a href="/docs/linux/man/3-pthread_tryjoin_np/">pthread_tryjoin_np</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
