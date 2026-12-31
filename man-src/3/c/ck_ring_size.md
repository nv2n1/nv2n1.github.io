---

title: "ck_ring_size(3)"
name: "ck_ring_size"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_ring_size/"
description: "ck_ring_size – return number of pointers enqueued in bounded FIFO"
---

<p><code>ck_ring_size</code> – return number of pointers enqueued in bounded FIFO</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_ring.h&gt;
unsigned int
ck_ring_size(ck_ring_t *ring);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_ring_size</code>(<var>3</var>) function returns the number of pointers currently enqueued in the buffer pointed to by <var>ring</var>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_ring_init/">ck_ring_init</a>(3), <a href="/docs/linux/man/3-ck_ring_enqueue_spmc/">ck_ring_enqueue_spmc</a>(3), <a href="/docs/linux/man/3-ck_ring_dequeue_spmc/">ck_ring_dequeue_spmc</a>(3), <a href="/docs/linux/man/3-ck_ring_trydequeue_spmc/">ck_ring_trydequeue_spmc</a>(3), <a href="/docs/linux/man/3-ck_ring_enqueue_spmc_size/">ck_ring_enqueue_spmc_size</a>(3), <a href="/docs/linux/man/3-ck_ring_dequeue_spsc/">ck_ring_dequeue_spsc</a>(3), <a href="/docs/linux/man/3-ck_ring_enqueue_spsc/">ck_ring_enqueue_spsc</a>(3), <a href="/docs/linux/man/3-ck_ring_enqueue_spsc_size/">ck_ring_enqueue_spsc_size</a>(3), <a href="/docs/linux/man/3-ck_ring_capacity/">ck_ring_capacity</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
