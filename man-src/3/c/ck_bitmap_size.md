---

title: "ck_bitmap_size(3)"
name: "ck_bitmap_size"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_bitmap_size/"
description: "ck_bitmap_size – returns necessary number of bytes for bitmap"
---

<p><code>ck_bitmap_size</code> – returns necessary number of bytes for bitmap</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_bitmap.h&gt;
unsigned int
ck_bitmap_size(unsigned int n_bits);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_bitmap_size</code>() function returns the number of bytes that are necessary to allocate for a bitmap that will contain the number of bits specified by <var>n_bits</var>.</p>
<p>This function is used to determine how many bytes to allocate for dynamically created bitmap objects. The allocated object must still be initialized using <a href="/docs/linux/man/3-ck_bitmap_init/">ck_bitmap_init</a>(3).</p> <h2>RETURN VALUES</h2>
<p>This function returns a non-zero value.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_bitmap_base/">ck_bitmap_base</a>(3), <a href="/docs/linux/man/3-ck_bitmap_init/">ck_bitmap_init</a>(3), ck_bitmap_set_mpmc(3), ck_bitmap_reset_mpmc(3), <a href="/docs/linux/man/3-ck_bitmap_test/">ck_bitmap_test</a>(3), <a href="/docs/linux/man/3-ck_bitmap_clear/">ck_bitmap_clear</a>(3), <a href="/docs/linux/man/3-ck_bitmap_bits/">ck_bitmap_bits</a>(3), <a href="/docs/linux/man/3-ck_bitmap_buffer/">ck_bitmap_buffer</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
