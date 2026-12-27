---
title: "io_uring_for_each_cqe(3)"
name: "io_uring_for_each_cqe"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_for_each_cqe/"
description: "io_uring_for_each_cqe – iterate pending completion events"
---

<p>io_uring_for_each_cqe – iterate pending completion events</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
io_uring_for_each_cqe(struct io_uring *ring,
                      unsigned head,
                      struct io_uring_cqe *cqe) { }</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_for_each_cqe</b>(3) is a macro helper that iterates completion events belonging to the <i>ring</i> using <i>head</i> as a temporary iterator, and points <i>cqe</i> to each pending event when iterating.</p>
<p>This helper provides an efficient way to iterate all pending events in the ring, and then advancing the CQ ring by calling <b>io_uring_cq_advance</b>(3) with the number of CQEs consumed when done. As updating the kernel visible CQ ring state involves an ordered write, doing it once for a number of events is more efficient than handling each completion separately and calling <b>io_uring_cqe_seen</b>(3) for each of them.</p>
 <h2>EXAMPLE</h2>
<pre>void handle_cqes(struct io_uring *ring)
{
	struct io_uring_cqe *cqe;
	unsigned head;
	unsigned i = 0;
	io_uring_for_each_cqe(ring, head, cqe) {
		/* handle completion */
		printf(&quot;cqe: %d\n&quot;, cqe-&gt;res);
		i++;
	}
	io_uring_cq_advance(ring, i);
}
</pre>
 <h2>RETURN VALUE</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>io_uring_wait_cqe_timeout</b>(3), <b>io_uring_wait_cqe</b>(3), <b>io_uring_wait_cqes</b>(3), <b>io_uring_cqe_seen</b>(3), <b>io_uring_buf_ring_cq_advance</b>(3)</p>
