---
title: "pthread_kill_other_threads_np(3)"
name: "pthread_kill_other_threads_np"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_kill_other_threads_np/"
description: "pthread_kill_other_threads_np – terminate all other threads in process"
---

<p>pthread_kill_other_threads_np – terminate all other threads in process</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
void pthread_kill_other_threads_np(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>pthread_kill_other_threads_np</b>() has an effect only in the LinuxThreads threading implementation. On that implementation, calling this function causes the immediate termination of all threads in the application, except the calling thread. The cancelation state and cancelation type of the to-be-terminated threads are ignored, and the cleanup handlers are not called in those threads.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_kill_other_threads_np ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>In the NPTL threading implementation, <b>pthread_kill_other_threads_np</b>() exists, but does nothing. (Nothing needs to be done, because the implementation does the right thing during an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).)</p> <h2>STANDARDS</h2>
<p>GNU; hence the suffix &quot;_np&quot; (nonportable) in the name.</p> <h2>HISTORY</h2>
<p>glibc 2.0</p> <h2>NOTES</h2>
<p><b>pthread_kill_other_threads_np</b>() is intended to be called just before a thread calls <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) or a similar function. This function is designed to address a limitation in the obsolete LinuxThreads implementation whereby the other threads of an application are not automatically terminated (as POSIX.1-2001 requires) during <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), <b><a href="/docs/linux/man/3-pthread_cancel/">pthread_cancel</a></b>(3), <b><a href="/docs/linux/man/3-pthread_setcancelstate/">pthread_setcancelstate</a></b>(3), <b><a href="/docs/linux/man/3-pthread_setcanceltype/">pthread_setcanceltype</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
