---
title: "libwget-bitmap(3)"
name: "libwget-bitmap"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-bitmap/"
description: "libwget-bitmap – Bitmap management functions"
---

<p>libwget-bitmap – Bitmap management functions</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct wget_bitmap_st</p><h3>Macros</h3><pre><code>#define bitmap_type uint64_t
#define bitmap_bits (sizeof(bitmap_type) * 8)
#define bitmap_shift 6
#define map(n)
#define bit(n)</code></pre><h3>Functions</h3><pre><code>void wget_bitmap_set (wget_bitmap *b, unsigned n)
void wget_bitmap_clear (wget_bitmap *b, unsigned n)
bool wget_bitmap_get (const wget_bitmap *b, unsigned n)
int wget_bitmap_init (wget_bitmap **b, unsigned bits)
void wget_bitmap_free (wget_bitmap **b)</code></pre><h2>Detailed Description</h2>
<p>Bitmap (bit array) implementation.</p>

<p>This is useful when you need a bitmap with more than 64 bits. Up to 64 bits you can use the C99 uint64_t as a standard C bitfield.</p>

<p>As a usage example, Wget2 uses bitmaps for options with lists of HTTP status codes, which have values of 100-699.</p> <h2>Macro Definition Documentation</h2> <h3>#define map( n)</h3>
<p><b>Value:</b></p>
<pre>(((wget_bitmap *)b)-&gt;map[(n) &gt;&gt; bitmap_shift])</pre>

 <h3>#define bit( n)</h3>
<p><b>Value:</b></p>
<pre>(((bitmap_type) 1) &lt;&lt; ((n) &amp; (bitmap_bits - 1)))</pre>

 <h2>Function Documentation</h2> <h3>void wget_bitmap_set (wget_bitmap * b, unsigned n)</h3>
<p><b>Parameters</b></p>
<p><i>b</i> Bitmap to act on
<br/>
<i>n</i> Number of the bit to set (0-...)</p>
<p>Set the bit n in the bitmap b.</p> <h3>void wget_bitmap_clear (wget_bitmap * b, unsigned n)</h3>
<p><b>Parameters</b></p>
<p><i>b</i> Bitmap to act on
<br/>
<i>n</i> Number of the bit to clear (0-...)</p>
<p>Clear the bit n in the bitmap b.</p> <h3>bool wget_bitmap_get (const wget_bitmap * b, unsigned n)</h3>
<p><b>Parameters</b></p>
<p><i>b</i> Bitmap to read from
<br/>
<i>n</i> Number of the bit of interest (0-...)</p>
<p><b>Returns</b></p>
<p>0 if bit n is cleared or if n is out of range 1 if bit is set</p>
<p>Returns whether the bit n is set or not.</p> <h3>int wget_bitmap_init (wget_bitmap ** b, unsigned bits)</h3>
<p><b>Parameters</b></p>
<p><i>b</i> Pointer to the allocated bitmap
<br/>
<i>bits</i> Number of bits</p>
<p><b>Returns</b></p>
<p>A <b>wget_error</b> value</p>
<p>Allocates a bitmap with a capacity of bits. It must be freed by <b>wget_bitmap_free()</b> after usage.</p> <h3>void wget_bitmap_free (wget_bitmap ** b)</h3>
<p><b>Parameters</b></p>
<p><i>b</i> Pointer to bitmap to free</p>
<p>Frees and clears the bitmap pointed to by b.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
