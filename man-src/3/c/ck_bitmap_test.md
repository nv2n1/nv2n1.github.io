---

title: "ck_bitmap_test(3)"
name: "ck_bitmap_test"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_bitmap_test/"
description: "ck_bitmap_test – determine if the bit at the specified index is set"
---

<p><code>ck_bitmap_test</code> – determine if the bit at the specified index is set</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_bitmap.h&gt;
bool
ck_bitmap_test(ck_bitmap_t *bitmap, unsigned int n);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_bitmap_test</code>() determines if the bit at the offset specified by the argument <var>n</var> is set to <code>1</code>.</p> <h2>RETURN VALUES</h2>
<p>This function returns <code>true</code> if the bit at the specified offset is set to <code>1</code> and otherwise returns <code>false</code>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_bitmap_base/">ck_bitmap_base</a>(3), <a href="/docs/linux/man/3-ck_bitmap_size/">ck_bitmap_size</a>(3), <a href="/docs/linux/man/3-ck_bitmap_init/">ck_bitmap_init</a>(3), ck_bitmap_set_mpmc(3), ck_bitmap_reset_mpmc(3), <a href="/docs/linux/man/3-ck_bitmap_clear/">ck_bitmap_clear</a>(3), <a href="/docs/linux/man/3-ck_bitmap_bits/">ck_bitmap_bits</a>(3), <a href="/docs/linux/man/3-ck_bitmap_buffer/">ck_bitmap_buffer</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
