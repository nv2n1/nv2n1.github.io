---
title: "io_uring_prep_connect(3)"
name: "io_uring_prep_connect"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_connect/"
description: "io_uring_prep_connect – prepare a connect request"
---

<p>io_uring_prep_connect – prepare a connect request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;liburing.h&gt;
void io_uring_prep_connect(struct io_uring_sqe *sqe,
                           int sockfd,
                           const struct sockaddr *addr,
                           socklen_t addrlen);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_connect</b>(3) function prepares a connect request. The submission queue entry <i>sqe</i> is setup to use the file descriptor <i>sockfd</i> to start connecting to the destination described by the socket address at <i>addr</i> and of structure length <i>addrlen</i>.</p>
<p>This function prepares an async <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) request. See that man page for details.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>NOTES</h2>
<p>As with any request that passes in data in a struct, that data must remain valid until the request has been successfully submitted. It need not remain valid until completion. Once a request has been submitted, the in-kernel state is stable. Very early kernels (5.4 and earlier) required state to be stable until the completion occurred. Applications can test for this behavior by inspecting the <b>IORING_FEAT_SUBMIT_STABLE</b> flag passed back from <b>io_uring_queue_init_params</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2)</p>
