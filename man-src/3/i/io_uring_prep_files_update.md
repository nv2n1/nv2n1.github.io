---
title: "io_uring_prep_files_update(3)"
name: "io_uring_prep_files_update"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_prep_files_update/"
description: "io_uring_prep_files_update – prepare a registered file update request"
---

<p>io_uring_prep_files_update – prepare a registered file update request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_prep_files_update(struct io_uring_sqe *sqe,
                                int *fds,
                                unsigned nr_fds,
                                int offset);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_prep_files_update</b>(3) function prepares a request for updating a number of previously registered file descriptors. The submission queue entry <i>sqe</i> is setup to use the file descriptor array pointed to by <i>fds</i> and of <i>nr_fds</i> in length to update that amount of previously registered files starting at offset <i>offset</i>.</p>
<p>Once a previously registered file is updated with a new one, the existing entry is updated and then removed from the table. This operation is equivalent to first unregistering that entry and then inserting a new one, just bundled into one combined operation.</p>
<p>If <i>offset</i> is specified as IORING_FILE_INDEX_ALLOC, io_uring will allocate free direct descriptors instead of having the application to pass, and store allocated direct descriptors into <i>fds</i> array, <i>cqe-&gt;res</i> will return the number of direct descriptors allocated.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>ERRORS</h2>
<p>These are the errors that are reported in the CQE <i>res</i> field. On success, <i>res</i> will contain the number of successfully updated file descriptors. On error, the following errors can occur.</p>
<dl> 
<dt><b>-ENOMEM</b></dt> 
<dd>The kernel was unable to allocate memory for the request.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>One of the fields set in the SQE was invalid.</dd> 
<dt><b>-EFAULT</b></dt> 
<dd>The kernel was unable to copy in the memory pointed to by <i>fds</i>.</dd> 
<dt><b>-EBADF</b></dt> 
<dd>On of the descriptors located in <i>fds</i> didn't refer to a valid file descriptor, or one of the file descriptors in the array referred to an io_uring instance.</dd> 
<dt><b>-EOVERFLOW</b></dt> 
<dd>The product of <i>offset</i> and <i>nr_fds</i> exceed the valid amount or overflowed.</dd>
</dl> <h2>NOTES</h2>
<p>As with any request that passes in data in a struct, that data must remain valid until the request has been successfully submitted. It need not remain valid until completion. Once a request has been submitted, the in-kernel state is stable. Very early kernels (5.4 and earlier) required state to be stable until the completion occurred. Applications can test for this behavior by inspecting the <b>IORING_FEAT_SUBMIT_STABLE</b> flag passed back from <b>io_uring_queue_init_params</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2)</p>
