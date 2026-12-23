---
title: "pthread_atfork(3)"
name: "pthread_atfork"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pthread_atfork/"
description: "pthread_atfork – register fork handlers"
---

<p>pthread_atfork – register fork handlers</p> <h2>LIBRARY</h2>
<p>POSIX threads library (<i>libpthread</i>, <i>-lpthread</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pthread.h&gt;
int pthread_atfork(typeof(void (void)) *prepare,
                   typeof(void (void)) *parent,
                   typeof(void (void)) *child);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pthread_atfork</b>() function registers fork handlers that are to be executed when <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) is called by any thread in a process. The handlers are executed in the context of the thread that calls <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2).</p>
<p>Three kinds of handler can be registered:</p>
<dl> 
<dt>•</dt> 
<dd><i>prepare</i> specifies a handler that is executed in the parent process before <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) processing starts.</dd> 
<dt>•</dt> 
<dd><i>parent</i> specifies a handler that is executed in the parent process after <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) processing completes.</dd> 
<dt>•</dt> 
<dd><i>child</i> specifies a handler that is executed in the child process after <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) processing completes.</dd>
</dl>
<p>Any of the three arguments may be NULL if no handler is needed in the corresponding phase of <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) processing.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pthread_atfork</b>() returns zero. On error, it returns an error number. <b>pthread_atfork</b>() may be called multiple times by a process to register additional handlers. The handlers for each phase are called in a specified order: the <i>prepare</i> handlers are called in reverse order of registration; the <i>parent</i> and <i>child</i> handlers are called in the order of registration.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Could not allocate memory to record the fork handler list entry.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>When <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) is called in a multithreaded process, only the calling thread is duplicated in the child process. The original intention of <b>pthread_atfork</b>() was to allow the child process to be returned to a consistent state. For example, at the time of the call to <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), other threads may have locked mutexes that are visible in the user-space memory duplicated in the child. Such mutexes would never be unlocked, since the threads that placed the locks are not duplicated in the child. The intent of <b>pthread_atfork</b>() was to provide a mechanism whereby the application (or a library) could ensure that mutexes and other process and thread state would be restored to a consistent state. In practice, this task is generally too difficult to be practicable.</p>
<p>After a <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) in a multithreaded process returns in the child, the child should call only async-signal-safe functions (see <b><a href="/docs/linux/man/7-signal-safety/">signal-safety</a></b>(7)) until such time as it calls <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) to execute a new program.</p>
<p>POSIX.1 specifies that <b>pthread_atfork</b>() shall not fail with the error <b>EINTR</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7)</p>
