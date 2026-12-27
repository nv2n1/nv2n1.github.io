---
title: "io_uring_prep_renameat(3)"
name: "io_uring_prep_renameat"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_renameat/"
description: "io_uring_prep_renameat – prepare a renameat request"
---

<p>io_uring_prep_renameat – prepare a renameat request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;
#include &lt;stdio.h&gt;
#include &lt;liburing.h&gt;
void io_uring_prep_renameat(struct io_uring_sqe *sqe,
                            int olddirfd,
                            const char *oldpath,
                            int newdirfd,
                            const char *newpath,
                            unsigned int flags);
void io_uring_prep_rename(struct io_uring_sqe *sqe,
                          const char *oldpath,
                          const char *newpath);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_renameat</b>(3) function prepares a renameat request. The submission queue entry <i>sqe</i> is setup to use the old directory file descriptor pointed to by <i>olddirfd</i> and old path pointed to by <i>oldpath</i> with the new directory file descriptor pointed to by <i>newdirfd</i> and the new path pointed to by <i>newpath</i> and using the specified flags in <i>flags</i>.</p>
<p>The <b>io_uring_prep_rename</b>(3) function prepares a rename request. The submission queue entry <i>sqe</i> is setup to use the old path pointed to by <i>oldpath</i> with the new path pointed to by <i>newpath</i>, both relative to the current working directory and using the specified flags in <i>flags</i>.</p>
<p>These functions prepare an async <b><a href="/docs/linux/man/2-renameat2/">renameat2</a></b>(2) or <b><a href="/docs/linux/man/2-rename/">rename</a></b>(2) request. If <i>flags</i> is zero, then this call is similar to the <b><a href="/docs/linux/man/2-renameat/">renameat</a></b>(2) system call. See those man pages for details.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>NOTES</h2>
<p>As with any request that passes in data in a struct, that data must remain valid until the request has been successfully submitted. It need not remain valid until completion. Once a request has been submitted, the in-kernel state is stable. Very early kernels (5.4 and earlier) required state to be stable until the completion occurred. Applications can test for this behavior by inspecting the <b>IORING_FEAT_SUBMIT_STABLE</b> flag passed back from <b>io_uring_queue_init_params</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b><a href="/docs/linux/man/2-renameat/">renameat</a></b>(2), <b><a href="/docs/linux/man/2-renameat2/">renameat2</a></b>(2), <b><a href="/docs/linux/man/2-rename/">rename</a></b>(2)</p>
