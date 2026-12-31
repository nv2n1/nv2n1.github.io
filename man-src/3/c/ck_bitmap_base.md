---

title: "ck_bitmap_base(3)"
name: "ck_bitmap_base"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_bitmap_base/"
description: "ck_bitmap_base – determine the size of a bit array in bytes"
---

<p><code>ck_bitmap_base</code> – determine the size of a bit array in bytes</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_bitmap.h&gt;
unsigned int
ck_bitmap_base(unsigned int n_bits);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_bitmap_base</code>() function returns the number of bytes that would be used to store the number of bits specified by <var>n_bits</var>.</p> <h2>RETURN VALUES</h2>
<p>This function returns a non-zero value that is guaranteed to be a multiple of <code>sizeof(CK_BITMAP_WORD)</code>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_bitmap_size/">ck_bitmap_size</a>(3), <a href="/docs/linux/man/3-ck_bitmap_init/">ck_bitmap_init</a>(3), <a href="/docs/linux/man/3-ck_bitmap_set/">ck_bitmap_set</a>(3), <a href="/docs/linux/man/3-ck_bitmap_reset/">ck_bitmap_reset</a>(3), <a href="/docs/linux/man/3-ck_bitmap_test/">ck_bitmap_test</a>(3), <a href="/docs/linux/man/3-ck_bitmap_clear/">ck_bitmap_clear</a>(3), <a href="/docs/linux/man/3-ck_bitmap_bits/">ck_bitmap_bits</a>(3), <a href="/docs/linux/man/3-ck_bitmap_buffer/">ck_bitmap_buffer</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
