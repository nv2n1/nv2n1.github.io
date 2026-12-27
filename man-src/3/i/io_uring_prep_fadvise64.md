---
title: "io_uring_prep_fadvise64(3)"
name: "io_uring_prep_fadvise64"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_fadvise64/"
description: "io_uring_prep_fadvise – prepare a fadvise request"
---

<p>io_uring_prep_fadvise – prepare a fadvise request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;
#include &lt;liburing.h&gt;
void io_uring_prep_fadvise(struct io_uring_sqe *sqe,
                           int fd,
                           __u64 offset,
                           __u32 len,
                           int advice);
void io_uring_prep_fadvise64(struct io_uring_sqe *sqe,
                             int fd,
                             __u64 offset,
                             off_t len,
                             int advice);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_fadvise</b>(3) function prepares an fadvise request. The submission queue entry <i>sqe</i> is setup to use the file descriptor pointed to by <i>fd</i> to start an fadvise operation at <i>offset</i> and of <i>len</i> length in bytes, giving it the advise located in <i>advice</i>.</p>
<p>The <b>io_uring_prep_fadvise64</b>(3) function works like <b>io_uring_prep_fadvise</b>(3) except that it takes a 64-bit length rather than just a 32-bit one. Older kernels may not support the 64-bit length variant. If this variant is attempted used on a kernel that doesn't support 64-bit lengths, then the request will get errored with <b>-EINVAL</b> in the results field of the CQE.</p>
<p>This function prepares an async <b><a href="/docs/linux/man/2-posix_fadvise/">posix_fadvise</a></b>(2) request. See that man page for details.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2), <b><a href="/docs/linux/man/2-posix_fadvise/">posix_fadvise</a></b>(2)</p>
