---
title: "io_uring_submit_and_wait_reg(3)"
name: "io_uring_submit_and_wait_reg"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_submit_and_wait_reg/"
description: "io_uring_submit_and_wait_reg – Sets up and registers fixed wait regions"
---

<p>io_uring_submit_and_wait_reg – Sets up and registers fixed wait regions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_submit_and_wait_reg(struct io_uring *ring,
                                 struct io_uring_cqe **cqe_ptr,
                                 unsigned wait_nr,
                                 int reg_index);
</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_submit_and_wait_reg</b>(3) submits previously prepared requests in the ring <i>ring</i> and waits for <i>wait_nr</i> completions using the registered wait index of <i>reg_index</i>. Upon successful return, the completion events are stored in the <i>cqe_ptr</i> array.</p>
<p>This function works like <b>io_uring_submit_and_wait_min_timeout</b>(3) in that it supports all the features of that helper, but rather than pass in all the information in a struct that needs copying, it references a registered wait index for which previously registered wait region holds information about how the wait should be performed. That includes information such as the overall timeout, the minimum timeout to be used, and so forth. See <b>io_uring_setup_register_region</b>(3) for the details on registered regions, specifically for registered wait regions.</p>
<p>Using registered wait regions has less overhead then other wait methods, as no copying of data is needed.</p>
<p>It's valid to use this function purely for waiting on events, even if no new requests should be submitted.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_submit_and_wait_reg</b>(3) returns the number of new requests submitted. On failure it returns <b>-errno</b>. If the kernel doesn't support this functionality, <b>-EINVAL</b> will be returned. If no events are submitted and the wait operation times out, then <b>-ETIME</b> will be returned.</p>
 <h2>SEE ALSO</h2>
<p><b>io_uring_register_region</b>(3)<b>,</b> <b>io_uring_submit_and_wait_min_timeout</b>(3)<b>,</b> <b>io_uring_submit_and_wait_timeout</b>(3)</p>
