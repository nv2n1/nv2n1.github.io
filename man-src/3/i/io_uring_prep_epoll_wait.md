---
title: "io_uring_prep_epoll_wait(3)"
name: "io_uring_prep_epoll_wait"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_epoll_wait/"
description: "io_uring_prep_epoll_wait – prepare an epoll wait request"
---

<p>io_uring_prep_epoll_wait – prepare an epoll wait request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/epoll.h&gt;
#include &lt;liburing.h&gt;
void io_uring_prep_epoll_wait(struct io_uring_sqe *sqe,
                              int fd,
                              struct epoll_event *events,
                              int maxevents,
                              unsigned flags );"
</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_epoll_wait</b>(3) function prepares an epoll_wait request. The submission queue entry <i>sqe</i> is setup to wait on a maximum of <i>maxevents</i> events on the epoll file descriptor indicated by <i>fd</i>, and filling the received events into the memory pointed to by <i>events</i>.</p>
<p>This function prepares an async <b><a href="/docs/linux/man/2-epoll_wait/">epoll_wait</a></b>(2) request. See that man page for details. The use case is mostly for legacy event loops, where certain file descriptors may still be using epoll for readiness notifications. Normally this would necessitate using epoll_wait with the io_uring fd added to that set as well, which is suboptimal as epoll doesn't provide the same kind of fine grained batch control and wakeup reductions that io_uring does. By using io_uring to read epoll events, the event loop can be entirely switched to io_uring, and reap the benefits of batch waiting and context switch reductions.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b><a href="/docs/linux/man/2-epoll_wait/">epoll_wait</a></b>(2)</p>
