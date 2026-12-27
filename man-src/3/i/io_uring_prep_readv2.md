---
title: "io_uring_prep_readv2(3)"
name: "io_uring_prep_readv2"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_readv2/"
description: "io_uring_prep_readv2 – prepare vector I/O read request with flags"
---

<p>io_uring_prep_readv2 – prepare vector I/O read request with flags</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/uio.h&gt;
#include &lt;liburing.h&gt;
void io_uring_prep_readv2(struct io_uring_sqe *sqe,
                          int fd,
                          const struct iovec *iovecs,
                          unsigned nr_vecs,
                          __u64 offset,
                          int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_readv2</b>(3) prepares a vectored IO read request. The submission queue entry <i>sqe</i> is setup to use the file descriptor <i>fd</i> to start reading <i>nr_vecs</i> into the <i>iovecs</i> array at the specified <i>offset</i>. The behavior of the function can be controlled with the <i>flags</i> parameter.</p>
<p>Supported values for <i>flags</i> are:</p>
<dl> 
<dt><b>RWF_HIPRI</b></dt> 
<dd>High priority request, poll if possible</dd> 
<dt><b>RWF_DSYNC</b></dt> 
<dd>per-IO O_DSYNC</dd> 
<dt><b>RWF_SYNC</b></dt> 
<dd>per-IO O_SYNC</dd> 
<dt><b>RWF_NOWAIT</b></dt> 
<dd>per-IO, return <b>-EAGAIN</b> if operation would block</dd> 
<dt><b>RWF_APPEND</b></dt> 
<dd>per-IO O_APPEND  </dd>
</dl>
<p>On files that support seeking, if the offset is set to <b>-1</b>, the read operation commences at the file offset, and the file offset is incremented by the number of bytes read. See <b><a href="/docs/linux/man/2-read/">read</a></b>(2) for more details. Note that for an async API, reading and updating the current file offset may result in unpredictable behavior, unless access to the file is serialized. It is not encouraged to use this feature, if it's possible to provide the desired IO offset from the application or library.</p>
<p>On files that are not capable of seeking, the offset must be 0 or -1.</p>
<p>After the read has been prepared, it can be submitted with one of the submit functions.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>The CQE <i>res</i> field will contain the result of the operation. See the related man page for details on possible values. Note that where synchronous system calls will return <b>-1</b> on failure and set <i>errno</i> to the actual error value, io_uring never uses <i>errno</i>. Instead it returns the negated <i>errno</i> directly in the CQE <i>res</i> field.</p> <h2>NOTES</h2>
<p>Unless an application explicitly needs to pass in more than one iovec, it is more efficient to use <b>io_uring_prep_read</b>(3) rather than this function, as no state has to be maintained for a non-vectored IO request. As with any request that passes in data in a struct, that data must remain valid until the request has been successfully submitted. It need not remain valid until completion. Once a request has been submitted, the in-kernel state is stable. Very early kernels (5.4 and earlier) required state to be stable until the completion occurred. Applications can test for this behavior by inspecting the <b>IORING_FEAT_SUBMIT_STABLE</b> flag passed back from <b>io_uring_queue_init_params</b>(3).</p>
<p>This function accepts an array of iovec's with a size_t number of bytes each, but io_uring_cqe's result code is an __s32 value, so in theory a short read with a large enough iov_len value could generate an ambiguous return. But the number of bytes actually transferred has the same limit as <b><a href="/docs/linux/man/2-read/">read</a></b>(2) so this cannot happen in practice.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_prep_read</b>(3), <b>io_uring_prep_readv</b>(3), <b>io_uring_submit</b>(3)</p>
