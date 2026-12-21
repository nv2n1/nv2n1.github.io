---
title: "pthread_self(3)"
name: "pthread_self"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_self/"
description: "pthread_self – obtain ID of the calling thread"
---

<p>pthread_self – obtain ID of the calling thread</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
pthread_t pthread_self(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_self</b>() function returns the ID of the calling thread. This is the same value that is returned in <i>*thread</i> in the <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3) call that created this thread.</p> <h2>RETURN VALUE</h2>
<p>This function always succeeds, returning the calling thread's ID.</p> <h2>ERRORS</h2>
<p>This function always succeeds.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_self ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>POSIX.1 allows an implementation wide freedom in choosing the type used to represent a thread ID; for example, representation using either an arithmetic type or a structure is permitted. Therefore, variables of type <i>pthread_t</i> can't portably be compared using the C equality operator (<b>==</b>); use <b><a href="/docs/linux/man/3-pthread_equal/">pthread_equal</a></b>(3) instead.</p>
<p>Thread identifiers should be considered opaque: any attempt to use a thread ID other than in pthreads calls is nonportable and can lead to unspecified results.</p>
<p>Thread IDs are guaranteed to be unique only within a process. A thread ID may be reused after a terminated thread has been joined, or a detached thread has terminated.</p>
<p>The thread ID returned by <b>pthread_self</b>() is not the same thing as the kernel thread ID returned by a call to <b><a href="/docs/linux/man/2-gettid/">gettid</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3), <b><a href="/docs/linux/man/3-pthread_equal/">pthread_equal</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
