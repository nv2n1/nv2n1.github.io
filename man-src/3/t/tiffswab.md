---
title: "TIFFswab(3)"
name: "tiffswab"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tiffswab/"
description: "TIFFswab – byte- and bit-swapping routines"
---

<p>TIFFswab – byte- and bit-swapping routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tiffio.h&gt;</code></pre><dl> 
<dt><b>const unsigned char *TIFFGetBitRevTable(int reversed)</b></dt> 

</dl><dl> 
<dt><b>void TIFFReverseBits(u_char *data, unsigned long nbytes)</b></dt> 

</dl><dl> 
<dt><b>void TIFFSwabShort(uint16_t *data)</b></dt> 

</dl><dl> 
<dt><b>void TIFFSwabLong(uint32_t *data)</b></dt> 

</dl><dl> 
<dt><b>void TIFFSwabLong8(uint64_t *lp)</b></dt> 

</dl><dl> 
<dt><b>void TIFFSwabFloat(float *fp)</b></dt> 

</dl><dl> 
<dt><b>void TIFFSwabDouble(double *dp)</b></dt> 

</dl><dl> 
<dt><b>void TIFFSwabArrayOfShort(uint16_t *wp, tmsize_t n)</b></dt> 

</dl><dl> 
<dt><b>void TIFFSwabArrayOfTriples(uint8_t *tp, tmsize_t n)</b></dt> 

</dl><dl> 
<dt><b>void TIFFSwabArrayOfLong(uint32_t *lp, tmsize_t n)</b></dt> 

</dl><dl> 
<dt><b>void TIFFSwabArrayOfLong8(uint64_t *lp, tmsize_t n)</b></dt> 

</dl><dl> 
<dt><b>void TIFFSwabArrayOfFloat(float *fp, tmsize_t n)</b></dt> 

</dl><dl> 
<dt><b>void TIFFSwabArrayOfDouble(double *dp, tmsize_t n)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>The following routines are used by the library to swap 16-, 32- and 64-bit data and to reverse the order of bits in bytes.</p>
<p><b>TIFFSwabShort()</b> and <b>TIFFSwabLong()</b> and <b>TIFFSwabFloat()</b> swap the bytes in a single 16- and 32-bit item, respectively.</p>
<p><b>TIFFSwabLong8()</b> and <b>TIFFSwabDouble()</b> swap the bytes in a single 64-bit item.</p>
<p><b>TIFFSwabArrayOfTriples()</b> swap the first and the third byte of each triple (three bytes) within the byte array. The second byte of each triple stays untouched.</p>
<p><b>TIFFSwabArrayOfShort()</b> and <b>TIFFSwabArrayOfLong()</b>, <b>TIFFSwabArrayOfFloat()</b> swap the bytes in an array of 16- and 32-bit items, respectively.</p>
<p><b>TIFFSwabArrayOfLong8()</b> and <b>TIFFSwabArrayOfDouble()</b> swap the bytes in an array of 64-bit items.</p>
<p><b>TIFFReverseBits()</b> replaces each byte in <i>data</i> with the equivalent bit-reversed value. This operation is performed with a lookup table, which is returned using the <b>TIFFGetBitRevTable()</b> function. The <i>reversed</i> parameter specifies which table should be returned. Supply <i>1</i> if you want bit reversal table. Supply <i>0</i> to get the table that do not reverse bit values. It is a lookup table that can be used as an &quot;identity function&quot;; i.e. TIFFNoBitRevTable[n] == n.</p> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>libtiff (3tiff)</p> <h2>Author</h2>
<p>LibTIFF contributors</p> <h2>Copyright</h2>
<p>1988-2025, LibTIFF contributors</p>
