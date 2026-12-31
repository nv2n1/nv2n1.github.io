---

title: "ck_bitmap_buffer(3)"
name: "ck_bitmap_buffer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_bitmap_buffer/"
description: "ck_bitmap_buffer – returns pointer to bit array"
---

<p><code>ck_bitmap_buffer</code> – returns pointer to bit array</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_bitmap.h&gt;
void *
ck_bitmap_buffer(ck_bitmap_t *bitmap);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_bitmap_buffer</code>() functions returns a pointer to the actual bit array. For ck_bitmap pointers, the bit array is of type CK_BITMAP_WORD[] and consists of ck_bitmap_base(bitmap) / sizeof(CK_BITMAP_WORD) elements. On currently supported 64-bit platforms <code>CK_BITMAP_WORD</code> is <code>uint64_t</code>. On currently supported 32-bit platforms <code>CK_BITMAP_WORD</code> is <code>uint32_t</code>.</p> <h2>RETURN VALUES</h2>
<p>This function returns a non-NULL value.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_bitmap_base/">ck_bitmap_base</a>(3), <a href="/docs/linux/man/3-ck_bitmap_size/">ck_bitmap_size</a>(3), <a href="/docs/linux/man/3-ck_bitmap_init/">ck_bitmap_init</a>(3), <a href="/docs/linux/man/3-ck_bitmap_set/">ck_bitmap_set</a>(3), <a href="/docs/linux/man/3-ck_bitmap_reset/">ck_bitmap_reset</a>(3), <a href="/docs/linux/man/3-ck_bitmap_test/">ck_bitmap_test</a>(3), <a href="/docs/linux/man/3-ck_bitmap_clear/">ck_bitmap_clear</a>(3), <a href="/docs/linux/man/3-ck_bitmap_bits/">ck_bitmap_bits</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
