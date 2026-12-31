---

title: "ck_ring_trydequeue_spmc(3)"
name: "ck_ring_trydequeue_spmc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_ring_trydequeue_spmc/"
description: "ck_ring_trydequeue_spmc – dequeue from bounded FIFO and allow for spurious failure"
---

<p><code>ck_ring_trydequeue_spmc</code> – dequeue from bounded FIFO and allow for spurious failure</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_ring.h&gt;
bool
ck_ring_trydequeue_spmc(ck_ring_t *ring, ck_ring_buffer_t *buffer, void *result);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_ring_trydequeue_spmc</code>(<var>3</var>) function attempts to dequeue a pointer from the bounded buffer pointed to by <var>ring</var> in FIFO fashion. The pointer is stored in the pointer pointed to by <var>result</var>. The buffer pointed to by <var>buffer</var> must be unique to <var>ring</var> and point to an array of ck_ring_buffer_t of sufficient length (according to the power-of-2 elements in the buffer). The decoupling of the ring from the buffer serves to address use-cases involving multiple address spaces and DMA, among others. If you are on non-POSIX platforms or wish for strict compliance with C, then it is recommended to pass a pointer of type void ** for <var>result</var>. This function is safe to call without locking for UINT_MAX concurrent <code>ck_ring_dequeue_spmc</code>(<var>3</var>) or <code>ck_ring_trydequeue_spmc</code>(<var>3</var>) invocations and up to one concurrent <code>ck_ring_enqueue_spmc</code>(<var>3</var>) or <code>ck_ring_tryenqueue_spmc</code>(<var>3</var>) invocation. This operation will always complete in a bounded number of steps. It is possible for the function to return false even if <var>ring</var> is non-empty. This</p> <h2>EXAMPLE</h2> <pre>#include &lt;ck_ring.h&gt;

/* This ring was previously initialized with ck_ring_init. */
ck_ring_t ring;

/* The ring was initialized for 1023 elements. */
ck_ring_buffer_t buffer[1024];

void
dequeue(void)
{
	void *result;

	/* Dequeue from ring until contention is actively observed. */
	while (ck_ring_trydequeue_spmc(&amp;ring, &amp;buffer, &amp;result) == true) {
		/*
		 * Results contains the oldest pointer in ring
		 * since the dequeue operation returned true.
		 */
		operation(result);
	}

	/* An empty ring was encountered, leave. */
	return;
}</pre> <h2>RETURN VALUES</h2>
<p>The function returns true if the dequeue operation completely successfully in a bounded number of steps. The result of the dequeue operation is stored in the value pointed to by <var>result</var>. Otherwise, the function will return false if the buffer was empty or if the operation could not be completed in a bounded number of steps. If the function returns false, then the contents of <var>result</var> are undefined.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_ring_init/">ck_ring_init</a>(3), <a href="/docs/linux/man/3-ck_ring_dequeue_spmc/">ck_ring_dequeue_spmc</a>(3), <a href="/docs/linux/man/3-ck_ring_enqueue_spmc/">ck_ring_enqueue_spmc</a>(3), <a href="/docs/linux/man/3-ck_ring_enqueue_spmc_size/">ck_ring_enqueue_spmc_size</a>(3), <a href="/docs/linux/man/3-ck_ring_dequeue_spsc/">ck_ring_dequeue_spsc</a>(3), <a href="/docs/linux/man/3-ck_ring_enqueue_spsc/">ck_ring_enqueue_spsc</a>(3), <a href="/docs/linux/man/3-ck_ring_enqueue_spsc_size/">ck_ring_enqueue_spsc_size</a>(3), <a href="/docs/linux/man/3-ck_ring_capacity/">ck_ring_capacity</a>(3), <a href="/docs/linux/man/3-ck_ring_size/">ck_ring_size</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
