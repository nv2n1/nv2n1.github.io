---
title: "io_uring_cq_advance(3)"
name: "io_uring_cq_advance"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_cq_advance/"
description: "io_uring_cq_advance – mark one or more io_uring completion events as consumed"
---

<p>io_uring_cq_advance – mark one or more io_uring completion events as consumed</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
void io_uring_cq_advance(struct io_uring *ring,
                          unsigned nr);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_cq_advance</b>(3) function marks <i>nr</i> IO completions belonging to the <i>ring</i> param as consumed.</p>
<p>After the caller has submitted a request with <b>io_uring_submit</b>(3), the application can retrieve the completion with <b>io_uring_wait_cqe</b>(3), <b>io_uring_peek_cqe</b>(3), or any of the other CQE retrieval helpers, and mark it as consumed with <b>io_uring_cqe_seen</b>(3).</p>
<p>The function <b>io_uring_cqe_seen</b>(3) calls the function <b>io_uring_cq_advance</b>(3).</p>
<p>Completions must be marked as seen, so their slot can get reused. Failure to do so will result in the same completion being returned on the next invocation.</p>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>io_uring_submit</b>(3), <b>io_uring_wait_cqe</b>(3), <b>io_uring_peek_cqe</b>(3), <b>io_uring_wait_cqes</b>(3), <b>io_uring_wait_cqe_timeout</b>(3), <b>io_uring_cqe_seen</b>(3)</p>
