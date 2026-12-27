---
title: "io_uring_prep_cmd_getsockname(3)"
name: "io_uring_prep_cmd_getsockname"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_cmd_getsockname/"
description: "io_uring_prep_cmd_getsockname – prepare a getsockname or getpeername request"
---

<p>io_uring_prep_cmd_getsockname – prepare a getsockname or getpeername request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
#include &lt;liburing.h&gt;
void io_uring_prep_cmd_getsockname(struct io_uring_sqe *sqe,
                                   int fd,
                                   struct sockaddr *sockaddr,
                                   socklen_t *sockaddr_len,
                                   int peer);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_cmd_getsockname</b>(3) function prepares a getsockname/getpeername request. The submission queue entry <i>sqe</i> is setup to fetch the locally bound address or peer address of the socket file descriptor pointed by <i>sockfd</i>. The parameter <i>sockaddr</i> points to a region of size <i>sockaddr_len</i> where the output is written. <i>sockaddr_len</i> is modified by the kernel on return to indicate how many bytes were written. The output address is the locally bound address if <i>peer</i> is set to <b>0</b> or the peer address if <i>peer</i> is set to <b>1</b>.</p>
<p>This function prepares an async <b><a href="/docs/linux/man/2-getsockname/">getsockname</a></b>(2) or <b><a href="/docs/linux/man/2-getpeername/">getpeername</a></b>(2) request. See those man pages for details.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field. Differently from the equivalent system calls, if the user attempts to use this operation on a non-socket file descriptor, the CQE error result is <i>ENOTSUP</i> instead of <i>ENOSOCK.</i></p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b><a href="/docs/linux/man/2-getsockname/">getsockname</a></b>(2), <b><a href="/docs/linux/man/2-getpeername/">getpeername</a></b>(2)</p>
