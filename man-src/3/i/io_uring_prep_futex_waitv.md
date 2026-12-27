---
title: "io_uring_prep_futex_waitv(3)"
name: "io_uring_prep_futex_waitv"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_futex_waitv/"
description: "io_uring_prep_futex_waitv – prepare a futex waitv request"
---

<p>io_uring_prep_futex_waitv – prepare a futex waitv request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/futex.h&gt;
#include &lt;unistd.h&gt;
#include &lt;liburing.h&gt;
void io_uring_prep_futex_waitv(struct io_uring_sqe *sqe,
                               const struct futex_waitv *futexv,
                               uint32_t nr_futex,
                               unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_futex_waitv</b>(3) function prepares a futex wait request for multiple futexes at the same time. The submission queue entry <i>sqe</i> is setup for waiting on all futexes given by <i>futexv</i> and <i>nr_futex</i> is the number of futexes in that array. <i>flags</i> must be set to the io_uring specific futex flags.</p>
<p>Unlike <b>io_uring_prep_futex_wait</b>(3), the desired bitset mask and values are passed in <i>futexv</i>.</p>
<p><i>flags</i> are currently unused and hence <b>0</b> must be passed.</p>
<p>This function prepares an async <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2) waitv request. See that man page for details.</p>
<p>Available since kernel 6.7.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>NOTES</h2>
<p>Unlike the sync futex syscalls that wait on a futex, io_uring does not support passing in a timeout for the request. Instead, applications are encouraged to use a linked timeout to abort the futex request at a given time, if desired.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b>io_uring_prep_futex_wait</b>(3), <b>io_uring_prep_futex_wake</b>(3), <b>io_uring_prep_link_timeout</b>(3), <b><a href="/docs/linux/man/2-futex/">futex</a></b>(2) <b>futex2</b>(2)</p>
