---
title: "io_uring_prep_provide_buffers(3)"
name: "io_uring_prep_provide_buffers"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_provide_buffers/"
description: "io_uring_prep_provide_buffers – prepare a provide buffers request"
---

<p>io_uring_prep_provide_buffers – prepare a provide buffers request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_provide_buffers(struct io_uring_sqe *sqe,
                                   void *addr,
                                   int len,
                                   int nr,
                                   int bgid,
                                   int bid);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_provide_buffers</b>(3) function prepares a request for providing the kernel with buffers. The submission queue entry <i>sqe</i> is setup to consume <i>nr</i> number of <i>len</i> sized buffers starting at <i>addr</i> and identified by the buffer group ID of <i>bgid</i> and numbered sequentially starting at <i>bid</i>.</p>
<p>This function sets up a request to provide buffers to the io_uring context that can be used by read or receive operations. This is done by filling in the SQE <i>buf_group</i> field and setting <b>IOSQE_BUFFER_SELECT</b> in the SQE <i>flags</i> member. If buffer selection is used for a request, no buffer should be provided in the address field. Instead, the group ID is set to match one that was previously provided to the kernel. The kernel will then select a buffer from this group for the IO operation. On successful completion of the IO request, the CQE <i>flags</i> field will have <b>IORING_CQE_F_BUFFER</b> set and the selected buffer ID will be indicated by the upper 16-bits of the <i>flags</i> field.</p>
<p>Different buffer group IDs can be used by the application to have different sizes or types of buffers available. Once a buffer has been consumed for an operation, it is no longer known to io_uring. It must be re-provided if so desired or freed by the application if no longer needed.</p>
<p>The buffer IDs are internally tracked from <i>bid</i> and sequentially ascending from that value. If <b>16</b> buffers are provided and start with an initial <i>bid</i> of 0, then the buffer IDs will range from <b>0..15</b>. The application must be aware of this to make sense of the buffer ID passed back in the CQE.</p>
<p>Buffer IDs always range from <b>0</b> to <b>65535 ,</b> as there are only 16-bits available in the CQE to pass them back. This range is independent of how the buffer group initially got created. Attempting to add buffer IDs larger than that, or buffer IDs that will wrap when cast to a 16-bit value, will cause the request to fail with <b>-E2BIG</b> or <b>-EINVAL .</b></p>
<p>Not all requests support buffer selection, as it only really makes sense for requests that receive data from the kernel rather than write or provide data. Currently, this mode of operation is supported for any file read or socket receive request. Attempting to use <b>IOSQE_BUFFER_SELECT</b> with a command that doesn't support it will result in a CQE <i>res</i> error of <b>-EINVAL</b>. Buffer selection will work with operations that take a <b>struct iovec</b> as its data destination, but only if 1 iovec is provided.</p> <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>These are the errors that are reported in the CQE <i>res</i> field. On success, <i>res</i> will contain <b>0</b> or the number of successfully provided buffers.</p>
<dl> 
<dt><b>-ENOMEM</b></dt> 
<dd>The kernel was unable to allocate memory for the request.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>One of the fields set in the SQE was invalid.</dd> 
<dt><b>-E2BIG</b></dt> 
<dd>The number of buffers provided was too big, or the <i>bid</i> was too big. A max value of <b>USHRT_MAX</b> buffers can be specified.</dd> 
<dt><b>-EFAULT</b></dt> 
<dd>Some of the user memory given was invalid for the application.</dd> 
<dt><b>-EOVERFLOW</b></dt> 
<dd>The product of <i>len</i> and <i>nr</i> exceed the valid amount or overflowed, or the sum of <i>addr</i> and the length of buffers overflowed.</dd> 
<dt><b>-EBUSY</b></dt> 
<dd>Attempt to update a slot that is already used.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2), <b>io_uring_prep_remove_buffers</b>(3)</p>
