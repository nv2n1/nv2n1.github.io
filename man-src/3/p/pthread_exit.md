---
title: "pthread_exit(3)"
name: "pthread_exit"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_exit/"
description: "pthread_exit – terminate calling thread"
---

<p>pthread_exit – terminate calling thread</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
[[noreturn]] void pthread_exit(void *retval);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_exit</b>() function terminates the calling thread and returns a value via <i>retval</i> that (if the thread is joinable) is available to another thread in the same process that calls <b><a href="/docs/linux/man/3-pthread_join/">pthread_join</a></b>(3).</p>
<p>Any clean-up handlers established by <b><a href="/docs/linux/man/3-pthread_cleanup_push/">pthread_cleanup_push</a></b>(3) that have not yet been popped, are popped (in the reverse of the order in which they were pushed) and executed. If the thread has any thread-specific data, then, after the clean-up handlers have been executed, the corresponding destructor functions are called, in an unspecified order.</p>
<p>When a thread terminates, process-shared resources (e.g., mutexes, condition variables, semaphores, and file descriptors) are not released, and functions registered using <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3) are not called.</p>
<p>After the last thread in a process terminates, the process terminates as by calling <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3) with an exit status of zero; thus, process-shared resources are released and functions registered using <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3) are called.</p> <h2>RETURN VALUE</h2>
<p>This function does not return to the caller.</p> <h2>ERRORS</h2>
<p>This function always succeeds.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_exit ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>Performing a return from the start function of any thread other than the main thread results in an implicit call to <b>pthread_exit</b>(), using the function's return value as the thread's exit status.</p>
<p>To allow other threads to continue execution, the main thread should terminate by calling <b>pthread_exit</b>() rather than <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3).</p>
<p>The value pointed to by <i>retval</i> should not be located on the calling thread's stack, since the contents of that stack are undefined after the thread terminates.</p> <h2>BUGS</h2>
<p>Currently, there are limitations in the kernel implementation logic for <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2)ing on a stopped thread group with a dead thread group leader. This can manifest in problems such as a locked terminal if a stop signal is sent to a foreground process whose thread group leader has already called <b>pthread_exit</b>().</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), <b><a href="/docs/linux/man/3-pthread_join/">pthread_join</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
