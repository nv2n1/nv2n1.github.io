---

title: "ck_ring_init(3)"
name: "ck_ring_init"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_ring_init/"
description: "ck_ring_init – initialize bounded FIFO"
---

<p><code>ck_ring_init</code> – initialize bounded FIFO</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_ring.h&gt;
void
ck_ring_init(ck_ring_t *ring, unsigned int size);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_ring_init</code>() function initializes a bounded FIFO buffer pointed to by <var>ring</var> for the storage of up to <var>size</var> number of pointers. The <var>size</var> argument must be a power-of-two greater than or equal to 4.</p> <h2>RETURN VALUES</h2>
<p>This function has no return value.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_ring_dequeue_spmc/">ck_ring_dequeue_spmc</a>(3), <a href="/docs/linux/man/3-ck_ring_trydequeue_spmc/">ck_ring_trydequeue_spmc</a>(3), <a href="/docs/linux/man/3-ck_ring_enqueue_spmc/">ck_ring_enqueue_spmc</a>(3), <a href="/docs/linux/man/3-ck_ring_enqueue_spmc_size/">ck_ring_enqueue_spmc_size</a>(3), <a href="/docs/linux/man/3-ck_ring_dequeue_spsc/">ck_ring_dequeue_spsc</a>(3), <a href="/docs/linux/man/3-ck_ring_enqueue_spsc/">ck_ring_enqueue_spsc</a>(3), <a href="/docs/linux/man/3-ck_ring_enqueue_spsc_size/">ck_ring_enqueue_spsc_size</a>(3), <a href="/docs/linux/man/3-ck_ring_capacity/">ck_ring_capacity</a>(3), <a href="/docs/linux/man/3-ck_ring_size/">ck_ring_size</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
