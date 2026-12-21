---
title: "pthread_testcancel(3)"
name: "pthread_testcancel"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_testcancel/"
description: "pthread_testcancel – request delivery of any pending cancelation request"
---

<p>pthread_testcancel – request delivery of any pending cancelation request</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
void pthread_testcancel(void);</code></pre><h2>DESCRIPTION</h2>
<p>Calling <b>pthread_testcancel</b>() creates a cancelation point within the calling thread, so that a thread that is otherwise executing code that contains no cancelation points will respond to a cancelation request.</p>
<p>If cancelability is disabled (using <b><a href="/docs/linux/man/3-pthread_setcancelstate/">pthread_setcancelstate</a></b>(3)), or no cancelation request is pending, then a call to <b>pthread_testcancel</b>() has no effect.</p> <h2>RETURN VALUE</h2>
<p>This function does not return a value. If the calling thread is canceled as a consequence of a call to this function, then the function does not return.</p> <h2>ERRORS</h2>
<p>This function always succeeds.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_testcancel ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.0. POSIX.1-2001.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/3-pthread_cleanup_push/">pthread_cleanup_push</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pthread_cancel/">pthread_cancel</a></b>(3), <b><a href="/docs/linux/man/3-pthread_cleanup_push/">pthread_cleanup_push</a></b>(3), <b><a href="/docs/linux/man/3-pthread_setcancelstate/">pthread_setcancelstate</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
