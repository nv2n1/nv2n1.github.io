---
title: "epoll_pwait2(2)"
name: "epoll_pwait2"
section: "2"
letter: "e"
url: "/docs/linux/man/2-epoll_pwait2/"
description: "epoll_wait, epoll_pwait, epoll_pwait2 – wait for an I/O event on an epoll file descriptor"
---

<p>epoll_wait, epoll_pwait, epoll_pwait2 – wait for an I/O event on an epoll file descriptor</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/epoll.h&gt;
int epoll_wait(int n;
               int epfd, struct epoll_event events[n], int n,
               int timeout);
int epoll_pwait(int n;
               int epfd, struct epoll_event events[n], int n,
               int timeout,
               const sigset_t *_Nullable sigmask);
int epoll_pwait2(int n;
               int epfd, struct epoll_event events[n], int n,
               const struct timespec *_Nullable timeout,
               const sigset_t *_Nullable sigmask);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>epoll_wait</b>() system call waits for events on the <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7) instance referred to by the file descriptor <i>epfd</i>. The buffer pointed to by <i>events</i> is used to return information from the ready list about file descriptors in the interest list that have some events available. Up to <i>n</i> are returned by <b>epoll_wait</b>(). The <i>n</i> argument must be greater than zero.</p>
<p>The <i>timeout</i> argument specifies the number of milliseconds that <b>epoll_wait</b>() will block. Time is measured against the <b>CLOCK_MONOTONIC</b> clock.</p>
<p>A call to <b>epoll_wait</b>() will block until either:</p>
<dl> 
<dt>•</dt> 
<dd>a file descriptor delivers an event;</dd> 
<dt>•</dt> 
<dd>the call is interrupted by a signal handler; or</dd> 
<dt>•</dt> 
<dd>the timeout expires.</dd>
</dl>
<p>Note that the <i>timeout</i> interval will be rounded up to the system clock granularity, and kernel scheduling delays mean that the blocking interval may overrun by a small amount. Specifying a <i>timeout</i> of -1 causes <b>epoll_wait</b>() to block indefinitely, while specifying a <i>timeout</i> equal to zero causes <b>epoll_wait</b>() to return immediately, even if no events are available.</p>
<p>The <i>struct epoll_event</i> is described in <b><a href="/docs/linux/man/3-epoll_event/">epoll_event</a></b>(3type).</p>
<p>The <i>data</i> field of each returned <i>epoll_event</i> structure contains the same data as was specified in the most recent call to <b><a href="/docs/linux/man/2-epoll_ctl/">epoll_ctl</a></b>(2) (<b>EPOLL_CTL_ADD</b>, <b>EPOLL_CTL_MOD</b>) for the corresponding open file descriptor.</p>
<p>The <i>events</i> field is a bit mask that indicates the events that have occurred for the corresponding open file description. See <b><a href="/docs/linux/man/2-epoll_ctl/">epoll_ctl</a></b>(2) for a list of the bits that may appear in this mask.</p> <h3>epoll_pwait()</h3>
<p>The relationship between <b>epoll_wait</b>() and <b>epoll_pwait</b>() is analogous to the relationship between <b><a href="/docs/linux/man/2-select/">select</a></b>(2) and <b><a href="/docs/linux/man/2-pselect/">pselect</a></b>(2): like <b><a href="/docs/linux/man/2-pselect/">pselect</a></b>(2), <b>epoll_pwait</b>() allows an application to safely wait until either a file descriptor becomes ready or until a signal is caught.</p>
<p>The following <b>epoll_pwait</b>() call:</p>

<pre>ready = epoll_pwait(epfd, &amp;events, n, timeout, &amp;sigmask);
</pre><p>is equivalent to <i>atomically</i> executing the following calls:</p>

<pre>sigset_t origmask;
pthread_sigmask(SIG_SETMASK, &amp;sigmask, &amp;origmask);
ready = epoll_wait(epfd, &amp;events, n, timeout);
pthread_sigmask(SIG_SETMASK, &amp;origmask, NULL);
</pre><p>The <i>sigmask</i> argument may be specified as NULL, in which case <b>epoll_pwait</b>() is equivalent to <b>epoll_wait</b>().</p> <h3>epoll_pwait2()</h3>
<p>The <b>epoll_pwait2</b>() system call is equivalent to <b>epoll_pwait</b>() except for the <i>timeout</i> argument. It takes an argument of type <i>timespec</i> to be able to specify nanosecond resolution timeout. This argument functions the same as in <b><a href="/docs/linux/man/2-pselect/">pselect</a></b>(2) and <b><a href="/docs/linux/man/2-ppoll/">ppoll</a></b>(2). If <i>timeout</i> is NULL, then <b>epoll_pwait2</b>() can block indefinitely.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>epoll_wait</b>() returns the number of file descriptors ready for the requested I/O operation, or zero if no file descriptor became ready during the requested <i>timeout</i> milliseconds. On failure, <b>epoll_wait</b>() returns -1 and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>epfd</i> is not a valid file descriptor.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>The memory area pointed to by <i>events</i> is not accessible with write permissions.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The call was interrupted by a signal handler before either (1) any of the requested events occurred or (2) the <i>timeout</i> expired; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>epfd</i> is not an <b>epoll</b> file descriptor, or <i>n</i> is less than or equal to zero.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>epoll_wait</b>()</dt> 
<dd>Linux 2.6, glibc 2.3.2.</dd> 
<dt><b>epoll_pwait</b>()</dt> 
<dd>Linux 2.6.19, glibc 2.6.</dd> 
<dt><b>epoll_pwait2</b>()</dt> 
<dd>Linux 5.11.</dd>
</dl> <h2>NOTES</h2>
<p>While one thread is blocked in a call to <b>epoll_wait</b>(), it is possible for another thread to add a file descriptor to the waited-upon <b>epoll</b> instance. If the new file descriptor becomes ready, it will cause the <b>epoll_wait</b>() call to unblock.</p>
<p>If more than <i>n</i> file descriptors are ready when <b>epoll_wait</b>() is called, then successive <b>epoll_wait</b>() calls will round robin through the set of ready file descriptors. This behavior helps avoid starvation scenarios, where a process fails to notice that additional file descriptors are ready because it focuses on a set of file descriptors that are already known to be ready.</p>
<p>Note that it is possible to call <b>epoll_wait</b>() on an <b>epoll</b> instance whose interest list is currently empty (or whose interest list becomes empty because file descriptors are closed or removed from the interest in another thread). The call will block until some file descriptor is later added to the interest list (in another thread) and that file descriptor becomes ready.</p> <h3>C library/kernel differences</h3>
<p>The raw <b>epoll_pwait</b>() and <b>epoll_pwait2</b>() system calls have a sixth argument, <i>size_t sigsetsize</i>, which specifies the size in bytes of the <i>sigmask</i> argument. The glibc <b>epoll_pwait</b>() wrapper function specifies this argument as a fixed value (equal to <i>sizeof(sigset_t)</i>).</p> <h2>BUGS</h2>
<p>Before Linux 2.6.37, a <i>timeout</i> value larger than approximately <i>LONG_MAX / HZ</i> milliseconds is treated as -1 (i.e., infinity). Thus, for example, on a system where <i>sizeof(long)</i> is 4 and the kernel <i>HZ</i> value is 1000, this means that timeouts greater than 35.79 minutes are treated as infinity.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-epoll_create/">epoll_create</a></b>(2), <b><a href="/docs/linux/man/2-epoll_ctl/">epoll_ctl</a></b>(2), <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7)</p>
