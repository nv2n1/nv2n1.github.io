---

title: "ck_ring_enqueue_spmc_size(3)"
name: "ck_ring_enqueue_spmc_size"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_ring_enqueue_spmc_size/"
description: "ck_ring_enqueue_spmc_size – enqueue pointer into bounded FIFO and return size of buffer"
---

<p><code>ck_ring_enqueue_spmc_size</code> – enqueue pointer into bounded FIFO and return size of buffer</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_ring.h&gt;
bool
ck_ring_enqueue_spmc_size(ck_ring_t *ring, ck_ring_buffer_t *buffer, void *entry, unsigned int *length);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_ring_enqueue_spmc</code>(<var>3</var>) function enqueues the pointer <var>entry</var> into the bounded buffer pointed to by <var>ring</var> in FIFO fashion. The buffer pointed to by <var>buffer</var> must be unique to <var>ring</var> and point to an array of ck_ring_buffer_t of sufficient length (according to the power-of-2 elements in the buffer). The decoupling of the ring from the buffer serves to address use-cases involving multiple address spaces and DMA, among others. If you are on non-POSIX platforms or wish for strict compliance with C, then it is recommended to pass a pointer of type void ** for <var>entry</var>. This function is safe to call without locking for UINT_MAX concurrent invocations of <code>ck_ring_dequeue_spmc</code>(<var>3</var>) or <code>ck_ring_trydequeue_spmc</code>(<var>3</var>). This function provides wait-free progress guarantees for one active invocation.</p> <h2>EXAMPLE</h2> <pre>#include &lt;ck_ring.h&gt;

/* This ring was previously initialized with ck_ring_init. */
ck_ring_t ring;

/* The ring was initialized for 1023 elements. */
ck_ring_buffer_t buffer[1024];

void
enqueue(void)
{
	void *entry = some_object;
	unsigned int length;

	/* Attempt to enqueue pointer to some_object into buffer. */
	if (ck_ring_enqueue_spmc_size(&amp;ring, &amp;buffer, &amp;entry, &amp;length) == false) {
		/*
		 * The buffer was full and the enqueue operation
		 * has failed.
		 */
		return;
	}

	/*
	 * If entry was the 101st or greater pointer in the buffer,
	 * do something.
	 */
	if (length &gt; 100) {
		do_something;
	}

	return;
}</pre> <h2>RETURN VALUES</h2>
<p>The function returns true if the value of <var>entry</var> was successfully enqueued into <var>ring</var>. The function will return false if the value of <var>entry</var> could not be enqueued which only occurs if <var>ring</var> was full. The number of entries in the buffer with respect to the point in time that <var>entry</var> is enqueued is stored in the integer pointed to by <var>length</var>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_ring_init/">ck_ring_init</a>(3), <a href="/docs/linux/man/3-ck_ring_dequeue_spmc/">ck_ring_dequeue_spmc</a>(3), <a href="/docs/linux/man/3-ck_ring_trydequeue_spmc/">ck_ring_trydequeue_spmc</a>(3), <a href="/docs/linux/man/3-ck_ring_enqueue_spmc/">ck_ring_enqueue_spmc</a>(3), <a href="/docs/linux/man/3-ck_ring_dequeue_spsc/">ck_ring_dequeue_spsc</a>(3), <a href="/docs/linux/man/3-ck_ring_enqueue_spsc/">ck_ring_enqueue_spsc</a>(3), <a href="/docs/linux/man/3-ck_ring_enqueue_spsc_size/">ck_ring_enqueue_spsc_size</a>(3), <a href="/docs/linux/man/3-ck_ring_capacity/">ck_ring_capacity</a>(3), <a href="/docs/linux/man/3-ck_ring_size/">ck_ring_size</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
