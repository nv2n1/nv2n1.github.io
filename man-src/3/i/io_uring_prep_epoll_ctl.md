---
title: "io_uring_prep_epoll_ctl(3)"
name: "io_uring_prep_epoll_ctl"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_epoll_ctl/"
description: "io_uring_prep_epoll_ctl – prepare an epoll_ctl request"
---

<p>io_uring_prep_epoll_ctl – prepare an epoll_ctl request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_epoll_ctl(struct io_uring_sqe *sqe,
                             int epfd,
                             int fd,
                             int op,
                             const struct epoll_event *ev);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_epoll_ctl</b>(3) function prepares an epoll control request. The submission queue entry <i>sqe</i> is setup to use the epoll instance referred to by <i>epfd</i>, performing the operation <i>op</i> on the file descriptor <i>fd</i>. The <i>ev</i> argument points to an <i>epoll_event</i> structure as defined in <b><a href="/docs/linux/man/2-epoll_ctl/">epoll_ctl</a></b>(2).</p>
<p>The <i>op</i> argument can be one of:</p>
<dl> 
<dt><b>EPOLL_CTL_ADD</b></dt> 
<dd>Add <i>fd</i> to the epoll instance.</dd> 
<dt><b>EPOLL_CTL_MOD</b></dt> 
<dd>Modify the settings for <i>fd</i>.</dd> 
<dt><b>EPOLL_CTL_DEL</b></dt> 
<dd>Remove <i>fd</i> from the epoll instance. <i>ev</i> is ignored for this operation. <p>This function prepares an async <b><a href="/docs/linux/man/2-epoll_ctl/">epoll_ctl</a></b>(2) request. See that man page for details.</p>  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation, 0 on success. On error, a negative errno value is returned. See <b><a href="/docs/linux/man/2-epoll_ctl/">epoll_ctl</a></b>(2) for possible error values.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b>io_uring_prep_epoll_wait</b>(3), <b><a href="/docs/linux/man/2-epoll_ctl/">epoll_ctl</a></b>(2)</p>
