---

title: "ck_bitmap_init(3)"
name: "ck_bitmap_init"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_bitmap_init/"
description: "ck_bitmap_init – initialize a bitmap"
---

<p><code>ck_bitmap_init</code> – initialize a bitmap</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_bitmap.h&gt;
void
ck_bitmap_init(ck_bitmap_t *bitmap, unsigned int n_bits, bool set);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_bitmap_init</code>() function initializes the bitmap pointed to by the <var>bitmap</var> pointer. The argument <var>n_bits</var> specifies the number of bits that are to be stored in the bitmap. The argument <var>set</var> determines whether the values of the bits in <var>bitmap</var> are to be initialized to <code>1</code> or <code>0</code>.</p>
<p>It is expected that <var>bitmap</var> points to a contiguous region of memory containing at least the number of bytes specified by <a href="/docs/linux/man/3-ck_bitmap_size/">ck_bitmap_size</a>(3).</p> <h2>RETURN VALUES</h2>
<p>This function has no return value.</p> <h2>ERRORS</h2>
<p>The behavior of <code>ck_bitmap_init</code>() is undefined if <var>bitmap</var> is not a pointer to a region of bytes of at least <a href="/docs/linux/man/3-ck_bitmap_size/">ck_bitmap_size</a>(3) length.</p>
<dl>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_bitmap_base/">ck_bitmap_base</a>(3), <a href="/docs/linux/man/3-ck_bitmap_size/">ck_bitmap_size</a>(3), <a href="/docs/linux/man/3-ck_bitmap_set/">ck_bitmap_set</a>(3), <a href="/docs/linux/man/3-ck_bitmap_reset/">ck_bitmap_reset</a>(3), <a href="/docs/linux/man/3-ck_bitmap_clear/">ck_bitmap_clear</a>(3), <a href="/docs/linux/man/3-ck_bitmap_test/">ck_bitmap_test</a>(3), <a href="/docs/linux/man/3-ck_bitmap_bits/">ck_bitmap_bits</a>(3), <a href="/docs/linux/man/3-ck_bitmap_buffer/">ck_bitmap_buffer</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
