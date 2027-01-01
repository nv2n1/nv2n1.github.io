---
title: "decenc_jpeg2000.c(3)"
name: "decenc_jpeg2000-c"
section: "3"
letter: "d"
url: "/docs/linux/man/3-decenc_jpeg2000-c/"
description: "decenc_jpeg2000.c – Decode/encode a JPEG2000 code stream."
---

<p>decenc_jpeg2000.c – Decode/encode a JPEG2000 code stream.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include 'jasper/jasper.h'
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;</code></pre><h3>Macros</h3><pre><code>#define MAXOPTSSIZE 1024
Maximum size of options.</code></pre><h3>Functions</h3><p>int dec_jpeg2000 (char *injpc, g2int bufsize, g2int *outfld) Decode a JPEG2000 code stream specified in the JPEG2000 Part-1 standard (i.e., ISO/IEC 15444-1) using JasPer Software. int enc_jpeg2000 (unsigned char *cin, g2int width, g2int height, g2int nbits, g2int ltype, g2int ratio, g2int retry, char *outjpc, g2int jpclen) Encode a grayscale image into a JPEG2000 code stream specified in the JPEG2000 Part-1 standard (i.e., ISO/IEC 15444-1) using JasPer Software. int g2c_dec_jpeg2000 (char *injpc, size_t bufsize, int *outfld) Decode a JPEG2000 code stream specified in the JPEG2000 Part-1 standard (i.e., ISO/IEC 15444-1) using JasPer Software. int g2c_enc_jpeg2000 (unsigned char *cin, int width, int height, int nbits, int ltype, int ratio, int retry, char *outjpc, size_t jpclen) Encode a grayscale image into a JPEG2000 code stream specified in the JPEG2000 Part-1 standard (i.e., ISO/IEC 15444-1) using JasPer Software. static int int_dec_jpeg2000 (char *injpc, g2int bufsize, void *outfld, int out_is_g2int) Decode a JPEG2000 code stream specified in the JPEG2000 Part-1 standard (i.e., ISO/IEC 15444-1) using JasPer Software.</p><h2>Detailed Description</h2>
<p>Decode/encode a JPEG2000 code stream.</p>

<p><b>Author</b></p>
<p>Alyson Stahl</p>
<p><b>Date</b></p>
<p>2024-14-08</p>
<p>Definition in file <b>decenc_jpeg2000.c</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define MAXOPTSSIZE 1024</h3>
<p>Maximum size of options.</p>
<p>Definition at line <b>12</b> of file <b>decenc_jpeg2000.c</b>.</p>
<p>Referenced by <b>enc_jpeg2000()</b>.</p> <h2>Function Documentation</h2> <h3>int dec_jpeg2000 (char * injpc, <b>g2int</b> bufsize, <b>g2int</b> * outfld)</h3>
<p>Decode a JPEG2000 code stream specified in the JPEG2000 Part-1 standard (i.e., ISO/IEC 15444-1) using JasPer Software.</p>
<p><b>Parameters</b></p>
<p><i>injpc</i> Pointer to buffer that holds the input JPEG2000 code stream.
<br/>
<i>bufsize</i> Length (in bytes) of the buffer that holds the input JPEG2000 code stream.
<br/>
<i>outfld</i> Pointer to <b>g2int</b> array, already allocated, that gets the unpacked data.</p>
<p><b>Returns</b></p> <ul> <li>0 Successful decode</li> <li><b>G2_JASPER_DECODE</b> Error decode jpeg2000 code stream.</li> <li><b>G2_JASPER_DECODE_COLOR</b> decoded image had multiple color components. Only grayscale is expected.</li> <li><b>G2_JASPER_INIT</b> Error inializing Jasper library.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert, Ed Hartnett</p>
<p>Definition at line <b>377</b> of file <b>decenc_jpeg2000.c</b>.</p>
<p>References <b>int_dec_jpeg2000()</b>.</p>
<p>Referenced by <b>jpcunpack_int()</b>.</p> <h3>int enc_jpeg2000 (unsigned char * cin, <b>g2int</b> width, <b>g2int</b> height, <b>g2int</b> nbits, <b>g2int</b> ltype, <b>g2int</b> ratio, <b>g2int</b> retry, char * outjpc, <b>g2int</b> jpclen)</h3>
<p>Encode a grayscale image into a JPEG2000 code stream specified in the JPEG2000 Part-1 standard (i.e., ISO/IEC 15444-1) using JasPer Software.</p>
<dl> 
<dt>•</dt> 
<dd>### Program History Log Date Programmer Comments 2002-12-02 Gilbert Initial 2004-12-16 Gilbert Added retry argument allowing increased guard bits. 2022-04-15 Hartnett Converted to use jas_ instead of jpc_ functions.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>cin</i> Packed matrix of Grayscale image values to encode.
<br/>
<i>width</i> width of image.
<br/>
<i>height</i> height of image.
<br/>
<i>nbits</i> depth (in bits) of image. i.e number of bits used to hold each data value.
<br/>
<i>ltype</i> indicator of lossless or lossy compression.</p><ul> <li>1, for lossy compression</li> <li>!= 1, for lossless compression</li>
</ul>
<p><i>ratio</i> target compression ratio. (ratio:1) Used only when ltype == 1. <br/> <i>retry</i> If 1 try increasing number of guard bits. <br/> <i>outjpc</i> Output encoded JPEG2000 code stream. <br/> <i>jpclen</i> Number of bytes allocated for the output JPEG2000 code stream in outjpc.</p> <p><b>Returns</b></p> <ul> <li>&gt; 0 = Length in bytes of encoded JPEG2000 code stream</li> <li><b>G2_JASPER_INIT</b> Error initializing jasper library.</li> <li><b>G2_JASPER_ENCODE</b> Error encode jpeg2000 code stream.</li>
</ul> <p><b>Note</b></p>
<p>Requires JasPer Software version 1.500.4 or 1.700.2 or later.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-12-02</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p>Definition at line <b>94</b> of file <b>decenc_jpeg2000.c</b>.</p>
<p>References <b>G2_JASPER_ENCODE</b>, <b>G2_JASPER_INIT</b>, <b>G2C_JASPER_JPEG_FORMAT_NAME</b>, <b>LOG</b>, and <b>MAXOPTSSIZE</b>.</p>
<p>Referenced by <b>g2c_enc_jpeg2000()</b>, and <b>jpcpack_int()</b>.</p> <h3>int g2c_dec_jpeg2000 (char * injpc, size_t bufsize, int * outfld)</h3>
<p>Decode a JPEG2000 code stream specified in the JPEG2000 Part-1 standard (i.e., ISO/IEC 15444-1) using JasPer Software.</p>
<p><b>Parameters</b></p>
<p><i>injpc</i> Pointer to buffer that holds the input JPEG2000 code stream.
<br/>
<i>bufsize</i> Length (in bytes) of the buffer that holds the input JPEG2000 code stream.
<br/>
<i>outfld</i> Pointer to int array, already allocated, that gets the unpacked data.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2_JASPER_DECODE</b> Error decode jpeg2000 code stream.</li> <li><b>G2_JASPER_DECODE_COLOR</b> decoded image had multiple color components. Only grayscale is expected.</li> <li><b>G2_JASPER_INIT</b> Error inializing Jasper library.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>9/7/22</p>
<p>Definition at line <b>350</b> of file <b>decenc_jpeg2000.c</b>.</p>
<p>References <b>int_dec_jpeg2000()</b>.</p> <h3>int g2c_enc_jpeg2000 (unsigned char * cin, int width, int height, int nbits, int ltype, int ratio, int retry, char * outjpc, size_t jpclen)</h3>
<p>Encode a grayscale image into a JPEG2000 code stream specified in the JPEG2000 Part-1 standard (i.e., ISO/IEC 15444-1) using JasPer Software.</p>
<p><b>Parameters</b></p>
<p><i>cin</i> Packed matrix of Grayscale image values to encode.
<br/>
<i>width</i> width of image.
<br/>
<i>height</i> height of image.
<br/>
<i>nbits</i> depth (in bits) of image. i.e number of bits used to hold each data value.
<br/>
<i>ltype</i> indicator of lossless or lossy compression.</p><ul> <li>1, for lossy compression</li> <li>!= 1, for lossless compression</li>
</ul>
<p><i>ratio</i> target compression ratio. (ratio:1) Used only when ltype == 1. <br/> <i>retry</i> If 1 try increasing number of guard bits. <br/> <i>outjpc</i> Output encoded JPEG2000 code stream. <br/> <i>jpclen</i> Number of bytes allocated for the output JPEG2000 code stream in outjpc.</p> <p><b>Returns</b></p> <ul> <li>&gt; 0 = Length in bytes of encoded JPEG2000 code stream</li> <li><b>G2_JASPER_INIT</b> Error initializing jasper library.</li> <li><b>G2_JASPER_ENCODE</b> Error encode jpeg2000 code stream.</li>
</ul> <p><b>Note</b></p>
<p>Requires JasPer Software version 1.500.4 or 1.700.2 or later.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-12-02</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p>Definition at line <b>45</b> of file <b>decenc_jpeg2000.c</b>.</p>
<p>References <b>enc_jpeg2000()</b>.</p> <h3>int int_dec_jpeg2000 (char * injpc, <b>g2int</b> bufsize, void * outfld, int out_is_g2int) [static]</h3>
<p>Decode a JPEG2000 code stream specified in the JPEG2000 Part-1 standard (i.e., ISO/IEC 15444-1) using JasPer Software.</p>
<p><b>Parameters</b></p>
<p><i>injpc</i> Pointer to buffer that holds the input JPEG2000 code stream.
<br/>
<i>bufsize</i> Length (in bytes) of the buffer that holds the input JPEG2000 code stream.
<br/>
<i>outfld</i> Pointer to either int or <b>g2int</b> array, already allocated, that gets the unpacked data.
<br/>
<i>out_is_g2int</i> Non-zero if the output array is of type <b>g2int</b> (i.e. 64-bit ints), zero if output is an int array (32-bits).</p>
<p><b>Returns</b></p> <ul> <li>0 Successful decode</li> <li><b>G2_JASPER_DECODE</b> Error decode jpeg2000 code stream.</li> <li><b>G2_JASPER_DECODE_COLOR</b> decoded image had multiple color components. Only grayscale is expected.</li> <li><b>G2_JASPER_INIT</b> Error inializing Jasper library.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-12-02</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p>Eric Engle</p> <p>Definition at line <b>221</b> of file <b>decenc_jpeg2000.c</b>.</p>
<p>References <b>G2_JASPER_DECODE</b>, <b>G2_JASPER_DECODE_COLOR</b>, <b>G2_JASPER_INIT</b>, <b>G2C_JASPER_JPEG_FORMAT_NAME</b>, <b>G2C_JASPER_MAX_MEM</b>, and <b>LOG</b>.</p>
<p>Referenced by <b>dec_jpeg2000()</b>, and <b>g2c_dec_jpeg2000()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
