---

title: "ck_bitmap_iterator_init(3)"
name: "ck_bitmap_iterator_init"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_bitmap_iterator_init/"
description: "ck_bitmap_iterator_init – initialize bitmap iterator"
---

<p><code>ck_bitmap_iterator_init</code> – initialize bitmap iterator</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_ht.h&gt;
void
ck_bitmap_iterator_init(ck_bitmap_iterator_t *iterator, ck_bitmap_t *bitmap);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_bitmap_iterator_init</code>() function will initialize the object pointed to by the <var>iterator</var> argument for use with <var>bitmap</var>.</p>
<p>An iterator is used to iterate through set bitmap bits with the <a href="/docs/linux/man/3-ck_bitmap_next/">ck_bitmap_next</a>(3) function.</p> <h2>RETURN VALUES</h2>
<p>The <code>ck_bitmap_iterator_init</code>() function does not return a value.</p> <h2>ERRORS</h2>
<p>This function will not fail.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_bitmap_base/">ck_bitmap_base</a>(3), <a href="/docs/linux/man/3-ck_bitmap_size/">ck_bitmap_size</a>(3), <a href="/docs/linux/man/3-ck_bitmap_init/">ck_bitmap_init</a>(3), <a href="/docs/linux/man/3-ck_bitmap_set/">ck_bitmap_set</a>(3), <a href="/docs/linux/man/3-ck_bitmap_reset/">ck_bitmap_reset</a>(3), <a href="/docs/linux/man/3-ck_bitmap_clear/">ck_bitmap_clear</a>(3), <a href="/docs/linux/man/3-ck_bitmap_bits/">ck_bitmap_bits</a>(3), <a href="/docs/linux/man/3-ck_bitmap_buffer/">ck_bitmap_buffer</a>(3), <a href="/docs/linux/man/3-ck_bitmap_next/">ck_bitmap_next</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
