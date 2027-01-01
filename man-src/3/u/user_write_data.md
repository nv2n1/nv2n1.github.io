---
title: "user_write_data(3)"
name: "user_write_data"
section: "3"
letter: "u"
url: "/docs/linux/man/3-user_write_data/"
description: "decenc_png.c – Decode/encode a PNG stream."
---

<p>decenc_png.c – Decode/encode a PNG stream.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;png.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;</code></pre><h3>Typedefs</h3><pre><code>typedef struct png_stream png_stream
Typedef for PNG stream.</code></pre><h3>Functions</h3><p>int dec_png (unsigned char *pngbuf, g2int *width, g2int *height, unsigned char *cout) Decode PNG. int enc_png (unsigned char *data, g2int width, g2int height, g2int nbits, unsigned char *pngbuf) Encode PNG. int g2c_dec_png (unsigned char *pngbuf, int *width, int *height, unsigned char *cout) Decode PNG. int g2c_enc_png (unsigned char *data, int width, int height, int nbits, unsigned char *pngbuf) Encode PNG. void user_flush_data (png_structp png_ptr) Dummy Custom flush function. void user_read_data (png_structp png_ptr, png_bytep data, png_uint_32 length) Custom read function used so that libpng will read a PNG stream from memory instead of a file on disk. void user_write_data (png_structp png_ptr, png_bytep data, png_uint_32 length) Custom write function used to that libpng will write to memory location instead of a file on disk.</p><h2>Detailed Description</h2>
<p>Decode/encode a PNG stream.</p>

<p><b>Author</b></p>
<p>Alyson Stahl</p>
<p><b>Date</b></p>
<p>2024-13-08</p>
<p>Definition in file <b>decenc_png.c</b>.</p> <h2>Typedef Documentation</h2> <h3>typedef struct png_stream png_stream</h3>
<p>Typedef for PNG stream.</p>
<p>Definition at line <b>21</b> of file <b>decenc_png.c</b>.</p> <h2>Function Documentation</h2> <h3>int dec_png (unsigned char * pngbuf, <b>g2int</b> * width, <b>g2int</b> * height, unsigned char * cout)</h3>
<p>Decode PNG.</p>
<p><b>Parameters</b></p>
<p><i>pngbuf</i> Pointer to PNG buffer.
<br/>
<i>width</i> Pointer to width.
<br/>
<i>height</i> Pointer to height.
<br/>
<i>cout</i> Output buffer.</p>
<p><b>Returns</b></p>
<p>0 for success, error code otherwise.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p>Definition at line <b>127</b> of file <b>decenc_png.c</b>.</p>
<p>References <b>G2C_PNG_HEIGHT_MAX</b>, <b>G2C_PNG_WIDTH_MAX</b>, and <b>user_read_data()</b>.</p>
<p>Referenced by <b>g2c_dec_png()</b>, and <b>pngunpack_int()</b>.</p> <h3>int enc_png (unsigned char * data, <b>g2int</b> width, <b>g2int</b> height, <b>g2int</b> nbits, unsigned char * pngbuf)</h3>
<p>Encode PNG.</p>
<p><b>Parameters</b></p>
<p><i>data</i> data.
<br/>
<i>width</i> width.
<br/>
<i>height</i> height.
<br/>
<i>nbits</i> number of bits.
<br/>
<i>pngbuf</i> PNG buffer.</p>
<p><b>Returns</b></p>
<p>PNG length, or negative number for error.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p>Definition at line <b>259</b> of file <b>decenc_png.c</b>.</p>
<p>References <b>user_flush_data()</b>, and <b>user_write_data()</b>.</p>
<p>Referenced by <b>g2c_enc_png()</b>, and <b>pngpack_int()</b>.</p> <h3>int g2c_dec_png (unsigned char * pngbuf, int * width, int * height, unsigned char * cout)</h3>
<p>Decode PNG.</p>
<p><b>Parameters</b></p>
<p><i>pngbuf</i> Pointer to PNG buffer.
<br/>
<i>width</i> Pointer to width.
<br/>
<i>height</i> Pointer to height.
<br/>
<i>cout</i> Output buffer.</p>
<p><b>Returns</b></p>
<p>0 for success, error code otherwise.</p>
<p><b>Author</b></p>
<p>Alyson Stahl</p>
<p>Definition at line <b>100</b> of file <b>decenc_png.c</b>.</p>
<p>References <b>dec_png()</b>.</p> <h3>int g2c_enc_png (unsigned char * data, int width, int height, int nbits, unsigned char * pngbuf)</h3>
<p>Encode PNG.</p>
<p><b>Parameters</b></p>
<p><i>data</i> data.
<br/>
<i>width</i> width.
<br/>
<i>height</i> height.
<br/>
<i>nbits</i> number of bits.
<br/>
<i>pngbuf</i> PNG buffer.</p>
<p><b>Returns</b></p>
<p>PNG length, or negative number for error.</p>
<p><b>Author</b></p>
<p>Alyson Stahl</p>
<p>Definition at line <b>237</b> of file <b>decenc_png.c</b>.</p>
<p>References <b>enc_png()</b>.</p> <h3>void user_flush_data (png_structp png_ptr)</h3>
<p>Dummy Custom flush function.</p>
<p><b>Parameters</b></p>
<p><i>png_ptr</i> Pointer to PNG struct.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p>Definition at line <b>83</b> of file <b>decenc_png.c</b>.</p>
<p>Referenced by <b>enc_png()</b>.</p> <h3>void user_read_data (png_structp png_ptr, png_bytep data, png_uint_32 length)</h3>
<p>Custom read function used so that libpng will read a PNG stream from memory instead of a file on disk.</p>
<p><b>Parameters</b></p>
<p><i>png_ptr</i> Pointer to PNG.
<br/>
<i>data</i> Pointer to data.
<br/>
<i>length</i> Length.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p>Definition at line <b>38</b> of file <b>decenc_png.c</b>.</p>
<p>Referenced by <b>dec_png()</b>.</p> <h3>void user_write_data (png_structp png_ptr, png_bytep data, png_uint_32 length)</h3>
<p>Custom write function used to that libpng will write to memory location instead of a file on disk.</p>
<p><b>Parameters</b></p>
<p><i>png_ptr</i> pointer
<br/>
<i>data</i> data
<br/>
<i>length</i> length</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p>Definition at line <b>62</b> of file <b>decenc_png.c</b>.</p>
<p>Referenced by <b>enc_png()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
