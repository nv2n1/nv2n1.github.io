---
title: "io_uring_wait_cqe_nr(3)"
name: "io_uring_wait_cqe_nr"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_wait_cqe_nr/"
description: "io_uring_wait_cqe_nr – wait for one or more io_uring completion events"
---

<p>io_uring_wait_cqe_nr – wait for one or more io_uring completion events</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_wait_cqe_nr(struct io_uring *ring,
                         struct io_uring_cqe **cqe_ptr,
                         unsigned wait_nr);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_wait_cqe_nr</b>(3) function returns <i>wait_nr</i> IO completion events from the queue belonging to the <i>ring</i> param, waiting for it if necessary. If the requested number of events are already available in the ring when invoked, no waiting will occur. The <i>cqe_ptr</i> param is filled in on success.</p>
<p>After the caller has submitted a request with <b>io_uring_submit</b>(3), the application can retrieve the completion with <b>io_uring_wait_cqe</b>(3).</p>
<p>Ideally used with a ring setup with <b>IORING_SETUP_SINGLE_ISSUER</b>|<b>IORING_SETUP_DEFER_TASKRUN</b> as that will greatly reduce the number of context switches that an application will see waiting on multiple requests.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_wait_cqe_nr</b>(3) returns 0 and the cqe_ptr param is filled in. On failure it returns <b>-errno</b>. The return value indicates the result of waiting for a CQE, and it has no relation to the CQE result itself.</p> <h2>SEE ALSO</h2>
<p><b>io_uring_queue_init_params</b>(3), <b>io_uring_submit</b>(3), <b>io_uring_wait_cqes</b>(3)</p>
