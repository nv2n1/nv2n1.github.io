---
title: "pthread_setcancelstate(3)"
name: "pthread_setcancelstate"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_setcancelstate/"
description: "pthread_setcancelstate, pthread_setcanceltype – set cancelability state and type"
---

<p>pthread_setcancelstate, pthread_setcanceltype – set cancelability state and type</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_setcancelstate(int state, int *oldstate);
int pthread_setcanceltype(int type, int *oldtype);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_setcancelstate</b>() sets the cancelability state of the calling thread to the value given in <i>state</i>. The previous cancelability state of the thread is returned in the buffer pointed to by <i>oldstate</i>. The <i>state</i> argument must have one of the following values:</p>
<dl> 
<dt><b>PTHREAD_CANCEL_ENABLE</b></dt> 
<dd>The thread is cancelable. This is the default cancelability state in all new threads, including the initial thread. The thread's cancelability type determines when a cancelable thread will respond to a cancelation request.</dd> 
<dt><b>PTHREAD_CANCEL_DISABLE</b></dt> 
<dd>The thread is not cancelable. If a cancelation request is received, it is blocked until cancelability is enabled.</dd>
</dl>
<p>The <b>pthread_setcanceltype</b>() sets the cancelability type of the calling thread to the value given in <i>type</i>. The previous cancelability type of the thread is returned in the buffer pointed to by <i>oldtype</i>. The <i>type</i> argument must have one of the following values:</p>
<dl> 
<dt><b>PTHREAD_CANCEL_DEFERRED</b></dt> 
<dd>A cancelation request is deferred until the thread next calls a function that is a cancelation point (see <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)). This is the default cancelability type in all new threads, including the initial thread.</dd>
<dd>Even with deferred cancelation, a cancelation point in an asynchronous signal handler may still be acted upon and the effect is as if it was an asynchronous cancelation.</dd></dl>
<dl> 
<dt><b>PTHREAD_CANCEL_ASYNCHRONOUS</b></dt> 
<dd>The thread can be canceled at any time. (Typically, it will be canceled immediately upon receiving a cancelation request, but the system doesn't guarantee this.)</dd>
</dl>
<p>The set-and-get operation performed by each of these functions is atomic with respect to other threads in the process calling the same function.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0; on error, they return a nonzero error number.</p> <h2>ERRORS</h2>
<p>The <b>pthread_setcancelstate</b>() can fail with the following error:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid value for <i>state</i>.</dd>
</dl>
<p>The <b>pthread_setcanceltype</b>() can fail with the following error:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid value for <i>type</i>.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>pthread_setcancelstate (), pthread_setcanceltype ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr> <tr> <td>pthread_setcancelstate (), pthread_setcanceltype ()</td> <td>Async-cancel safety</td> <td>AC-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.0 POSIX.1-2001.</p> <h2>NOTES</h2>
<p>For details of what happens when a thread is canceled, see <b><a href="/docs/linux/man/3-pthread_cancel/">pthread_cancel</a></b>(3).</p>
<p>Briefly disabling cancelability is useful if a thread performs some critical action that must not be interrupted by a cancelation request. Beware of disabling cancelability for long periods, or around operations that may block for long periods, since that will render the thread unresponsive to cancelation requests.</p> <h3>Asynchronous cancelability</h3>
<p>Setting the cancelability type to <b>PTHREAD_CANCEL_ASYNCHRONOUS</b> is rarely useful. Since the thread could be canceled at <i>any</i> time, it cannot safely reserve resources (e.g., allocating memory with <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)), acquire mutexes, semaphores, or locks, and so on. Reserving resources is unsafe because the application has no way of knowing what the state of these resources is when the thread is canceled; that is, did cancelation occur before the resources were reserved, while they were reserved, or after they were released? Furthermore, some internal data structures (e.g., the linked list of free blocks managed by the <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) family of functions) may be left in an inconsistent state if cancelation occurs in the middle of the function call. Consequently, clean-up handlers cease to be useful.</p>
<p>Functions that can be safely asynchronously canceled are called <i>async-cancel-safe functions</i>. POSIX.1-2001 and POSIX.1-2008 require only that <b><a href="/docs/linux/man/3-pthread_cancel/">pthread_cancel</a></b>(3), <b>pthread_setcancelstate</b>(), and <b>pthread_setcanceltype</b>() be async-cancel-safe. In general, other library functions can't be safely called from an asynchronously cancelable thread.</p>
<p>One of the few circumstances in which asynchronous cancelability is useful is for cancelation of a thread that is in a pure compute-bound loop.</p> <h3>Portability notes</h3>
<p>The Linux threading implementations permit the <i>oldstate</i> argument of <b>pthread_setcancelstate</b>() to be NULL, in which case the information about the previous cancelability state is not returned to the caller. Many other implementations also permit a NULL <i>oldstat</i> argument, but POSIX.1 does not specify this point, so portable applications should always specify a non-NULL value in <i>oldstate</i>. A precisely analogous set of statements applies for the <i>oldtype</i> argument of <b>pthread_setcanceltype</b>().</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/3-pthread_cancel/">pthread_cancel</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pthread_cancel/">pthread_cancel</a></b>(3), <b><a href="/docs/linux/man/3-pthread_cleanup_push/">pthread_cleanup_push</a></b>(3), <b><a href="/docs/linux/man/3-pthread_testcancel/">pthread_testcancel</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
