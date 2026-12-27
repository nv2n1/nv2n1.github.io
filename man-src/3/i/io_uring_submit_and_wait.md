---
title: "io_uring_submit_and_wait(3)"
name: "io_uring_submit_and_wait"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_submit_and_wait/"
description: "io_uring_submit_and_wait – submit requests to the submission queue and wait for completion"
---

<p>io_uring_submit_and_wait – submit requests to the submission queue and wait for completion</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_submit_and_wait(struct io_uring *ring,
                             unsigned wait_nr);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_submit_and_wait</b>(3) function submits the next requests from the submission queue belonging to the <i>ring</i> and waits for <i>wait_nr</i> completion events.</p>
<p>After the caller retrieves a submission queue entry (SQE) with <b>io_uring_get_sqe</b>(3) and prepares the SQE, it can be submitted with <b>io_uring_submit_and_wait</b>(3)<b>.</b></p>
<p>Ideally used with a ring setup with <b>IORING_SETUP_SINGLE_ISSUER</b>|<b>IORING_SETUP_DEFER_TASKRUN</b> as that will greatly reduce the number of context switches that an application will see waiting on multiple requests.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_submit_and_wait</b>(3) returns the number of submitted submission queue entries. On failure it returns <b>-errno</b>.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_queue_init_params</b>(3), <b>io_uring_get_sqe</b>(3), <b>io_uring_submit</b>(3), <b>io_uring_submit_and_wait_timeout</b>(3)</p>
