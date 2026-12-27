---
title: "io_uring_prep_bind(3)"
name: "io_uring_prep_bind"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_bind/"
description: "io_uring_prep_bind – prepare a bind request"
---

<p>io_uring_prep_bind – prepare a bind request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
#include &lt;liburing.h&gt;
void io_uring_prep_bind(struct io_uring_sqe *sqe,
                          int sockfd,
                          const struct sockaddr *addr,
                          socklen_t addrlen);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_bind</b>(3) function prepares a bind request. The submission queue entry <i>sqe</i> is setup to assign the network address at <i>addr</i>, of length <i>addrlen</i>, to the socket descriptor <i>sockfd.</i></p>
<p>This function prepares an async <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) request. See that man page for details.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2)</p>
