---
title: "io_uring_cqe_seen(3)"
name: "io_uring_cqe_seen"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_cqe_seen/"
description: "io_uring_cqe_seen – mark io_uring completion event as consumed"
---

<p>io_uring_cqe_seen – mark io_uring completion event as consumed</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_cqe_seen(struct io_uring *ring,
                       struct io_uring_cqe *cqe);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_cqe_seen</b>(3) function marks the IO completion <i>cqe</i> belonging to the <i>ring</i> param as consumed.</p>
<p>After the caller has submitted a request with <b>io_uring_submit</b>(3), the application can retrieve the completion with <b>io_uring_wait_cqe</b>(3), <b>io_uring_peek_cqe</b>(3), or any of the other CQE retrieval helpers, and mark it as consumed with <b>io_uring_cqe_seen</b>(3).</p>
<p>Completions must be marked as completed so their slot can get reused.</p> <h2>RETURN VALUE</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>io_uring_submit</b>(3), <b>io_uring_peek_cqe</b>(3), <b>io_uring_wait_cqe</b>(3), <b>io_uring_wait_cqes</b>(3), <b>io_uring_wait_cqe_timeout</b>(3)</p>
