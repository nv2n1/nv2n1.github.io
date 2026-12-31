---

title: "ck_bitmap_reset(3)"
name: "ck_bitmap_reset"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_bitmap_reset/"
description: "ck_bitmap_reset – resets the bit at the specified index"
---

<p><code>ck_bitmap_reset</code> – resets the bit at the specified index</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_bitmap.h&gt;
void
ck_bitmap_reset(ck_bitmap_t *bitmap, unsigned int n);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_bitmap_reset</code>() resets the bit at offset specified by the argument <var>n</var> to <code>0</code>.</p> <h2>RETURN VALUES</h2>
<p>This function has no return value.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_bitmap_base/">ck_bitmap_base</a>(3), <a href="/docs/linux/man/3-ck_bitmap_size/">ck_bitmap_size</a>(3), <a href="/docs/linux/man/3-ck_bitmap_init/">ck_bitmap_init</a>(3), <a href="/docs/linux/man/3-ck_bitmap_set/">ck_bitmap_set</a>(3), <a href="/docs/linux/man/3-ck_bitmap_clear/">ck_bitmap_clear</a>(3), <a href="/docs/linux/man/3-ck_bitmap_test/">ck_bitmap_test</a>(3), <a href="/docs/linux/man/3-ck_bitmap_bits/">ck_bitmap_bits</a>(3), <a href="/docs/linux/man/3-ck_bitmap_buffer/">ck_bitmap_buffer</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
