---

title: "ck_bitmap_bits(3)"
name: "ck_bitmap_bits"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_bitmap_bits/"
description: "ck_bitmap_bits – return number of addressable bits in bitmap"
---

<p><code>ck_bitmap_bits</code> – return number of addressable bits in bitmap</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_bitmap.h&gt;
unsigned int
ck_bitmap_bits(ck_bitmap_t *bitmap);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_bitmap_bits</code>() function returns the maximum number of addressable bits in the object pointed to by <var>bitmap</var>.</p> <h2>RETURN VALUES</h2>
<p>This function returns a non-zero value.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_bitmap_base/">ck_bitmap_base</a>(3), <a href="/docs/linux/man/3-ck_bitmap_size/">ck_bitmap_size</a>(3), <a href="/docs/linux/man/3-ck_bitmap_init/">ck_bitmap_init</a>(3), <a href="/docs/linux/man/3-ck_bitmap_set/">ck_bitmap_set</a>(3), <a href="/docs/linux/man/3-ck_bitmap_reset/">ck_bitmap_reset</a>(3), <a href="/docs/linux/man/3-ck_bitmap_test/">ck_bitmap_test</a>(3), <a href="/docs/linux/man/3-ck_bitmap_clear/">ck_bitmap_clear</a>(3), <a href="/docs/linux/man/3-ck_bitmap_buffer/">ck_bitmap_buffer</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
