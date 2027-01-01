---
title: "decenc_aec.c(3)"
name: "decenc_aec-c"
section: "3"
letter: "d"
url: "/docs/linux/man/3-decenc_aec-c/"
description: "decenc_aec.c – Decode/encode an AEC code stream."
---

<p>decenc_aec.c – Decode/encode an AEC code stream.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;libaec.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;</code></pre><h3>Functions</h3><p>int dec_aec (unsigned char *cpack, g2int len, g2int nbits, g2int flags, g2int block_size, g2int rsi, unsigned char *cfld, g2int cfldlen) Decode an AEC code stream specified in the CCSDS 121.0-B-3 Blue Book. int enc_aec (unsigned char *data, g2int ctemplen, g2int nbits, g2int flags, g2int block_size, g2int rsi, unsigned char *aecbuf, g2int *aecbuflen) Encode data into an AEC code stream specified in the CCSDS 121.0-B-3 Blue Book. int g2c_dec_aec (unsigned char *cpack, int len, int nbits, int flags, int block_size, int rsi, unsigned char *cfld, int cfldlen) Decode an AEC code stream specified in the CCSDS 121.0-B-3 Blue Book. int g2c_enc_aec (unsigned char *data, int ctemplen, int nbits, int flags, int block_size, int rsi, unsigned char *aecbuf, int *aecbuflen) Encode data into an AEC code stream specified in the CCSDS 121.0-B-3 Blue Book.</p><h2>Detailed Description</h2>
<p>Decode/encode an AEC code stream.</p>

<p><b>Author</b></p>
<p>Eric Engle</p>
<p><b>Date</b></p>
<p>2023-10-16</p>
<p>Definition in file <b>decenc_aec.c</b>.</p> <h2>Function Documentation</h2> <h3>int dec_aec (unsigned char * cpack, <b>g2int</b> len, <b>g2int</b> nbits, <b>g2int</b> flags, <b>g2int</b> block_size, <b>g2int</b> rsi, unsigned char * cfld, <b>g2int</b> cfldlen)</h3>
<p>Decode an AEC code stream specified in the CCSDS 121.0-B-3 Blue Book.</p>
<p><b>Parameters</b></p>
<p><i>cpack</i> Pointer to buffer that holds the input AEC code stream.
<br/>
<i>len</i> Length (in bytes) of the buffer that holds the input AEC code stream.
<br/>
<i>nbits</i> CCSDS bits per sample.
<br/>
<i>flags</i> CCSDS compression options mask.
<br/>
<i>block_size</i> CCSDS block size.
<br/>
<i>rsi</i> CCSDS reference sample interval.
<br/>
<i>cfld</i> Pointer to output buffer from the AEC decoder.
<br/>
<i>cfldlen</i> length of output buffer.</p>
<p><b>Returns</b></p> <ul> <li>&gt;0 Length of data from AEC decoder</li> <li>0 Successful decode (AEC_OK)</li> <li>-1 AEC_CONF_ERROR</li> <li>-2 AEC_STREAM_ERROR</li> <li>-3 AEC_DATA_ERROR</li> <li>-4 AEC_MEM_ERROR</li> <li>-5 AEC_RSI_OFFSETS_ERROR</li>
</ul> <p><b>Author</b></p>
<p>Eric Engle</p>
<p><b>Date</b></p>
<p>2023-10-16</p>
<p>Definition at line <b>38</b> of file <b>decenc_aec.c</b>.</p>
<p>References <b>LOG</b>.</p>
<p>Referenced by <b>aecunpack_int()</b>, and <b>g2c_dec_aec()</b>.</p> <h3>int enc_aec (unsigned char * data, <b>g2int</b> ctemplen, <b>g2int</b> nbits, <b>g2int</b> flags, <b>g2int</b> block_size, <b>g2int</b> rsi, unsigned char * aecbuf, <b>g2int</b> * aecbuflen)</h3>
<p>Encode data into an AEC code stream specified in the CCSDS 121.0-B-3 Blue Book.</p>
<p><b>Parameters</b></p>
<p><i>data</i> Pointer to buffer that holds the input data.
<br/>
<i>ctemplen</i> Length (in bytes) of the buffer that holds the input data..
<br/>
<i>nbits</i> CCSDS bits per sample.
<br/>
<i>flags</i> CCSDS compression options mask.
<br/>
<i>block_size</i> CCSDS block size.
<br/>
<i>rsi</i> CCSDS reference sample interval.
<br/>
<i>aecbuf</i> Pointer to buffer holding the AEC encoded stream.
<br/>
<i>aecbuflen</i> Length of AEC code stream.</p>
<p><b>Returns</b></p> <ul> <li>&gt;0 Exact length of AEC encoded data.</li> <li>0 Successful decode (AEC_OK)</li> <li>-1 AEC_CONF_ERROR</li> <li>-2 AEC_STREAM_ERROR</li> <li>-3 AEC_DATA_ERROR</li> <li>-4 AEC_MEM_ERROR</li> <li>-5 AEC_RSI_OFFSETS_ERROR</li>
</ul> <p><b>Author</b></p>
<p>Eric Engle</p>
<p><b>Date</b></p>
<p>2023-10-16</p>
<p>Definition at line <b>108</b> of file <b>decenc_aec.c</b>.</p>
<p>References <b>LOG</b>.</p>
<p>Referenced by <b>aecpack_int()</b>, and <b>g2c_enc_aec()</b>.</p> <h3>int g2c_dec_aec (unsigned char * cpack, int len, int nbits, int flags, int block_size, int rsi, unsigned char * cfld, int cfldlen)</h3>
<p>Decode an AEC code stream specified in the CCSDS 121.0-B-3 Blue Book.</p>
<p><b>Parameters</b></p>
<p><i>cpack</i> Pointer to buffer that holds the input AEC code stream.
<br/>
<i>len</i> Length (in bytes) of the buffer that holds the input AEC code stream.
<br/>
<i>nbits</i> CCSDS bits per sample.
<br/>
<i>flags</i> CCSDS compression options mask.
<br/>
<i>block_size</i> CCSDS block size.
<br/>
<i>rsi</i> CCSDS reference sample interval.
<br/>
<i>cfld</i> Pointer to output buffer from the AEC decoder.
<br/>
<i>cfldlen</i> length of output buffer.</p>
<p><b>Returns</b></p> <ul> <li>&gt;0 Length of data from AEC decoder</li> <li>0 Successful decode (AEC_OK)</li> <li>-1 AEC_CONF_ERROR</li> <li>-2 AEC_STREAM_ERROR</li> <li>-3 AEC_DATA_ERROR</li> <li>-4 AEC_MEM_ERROR</li> <li>-5 AEC_RSI_OFFSETS_ERROR</li>
</ul> <p><b>Author</b></p>
<p>Alyson Stahl</p>
<p><b>Date</b></p>
<p>10/2025</p>
<p>Definition at line <b>179</b> of file <b>decenc_aec.c</b>.</p>
<p>References <b>dec_aec()</b>.</p> <h3>int g2c_enc_aec (unsigned char * data, int ctemplen, int nbits, int flags, int block_size, int rsi, unsigned char * aecbuf, int * aecbuflen)</h3>
<p>Encode data into an AEC code stream specified in the CCSDS 121.0-B-3 Blue Book.</p>
<p><b>Parameters</b></p>
<p><i>data</i> Pointer to buffer that holds the input data.
<br/>
<i>ctemplen</i> Length (in bytes) of the buffer that holds the input data..
<br/>
<i>nbits</i> CCSDS bits per sample.
<br/>
<i>flags</i> CCSDS compression options mask.
<br/>
<i>block_size</i> CCSDS block size.
<br/>
<i>rsi</i> CCSDS reference sample interval.
<br/>
<i>aecbuf</i> Pointer to buffer holding the AEC encoded stream.
<br/>
<i>aecbuflen</i> Length of AEC code stream.</p>
<p><b>Returns</b></p> <ul> <li>&gt;0 Exact length of AEC encoded data.</li> <li>0 Successful decode (AEC_OK)</li> <li>-1 AEC_CONF_ERROR</li> <li>-2 AEC_STREAM_ERROR</li> <li>-3 AEC_DATA_ERROR</li> <li>-4 AEC_MEM_ERROR</li> <li>-5 AEC_RSI_OFFSETS_ERROR</li>
</ul> <p><b>Author</b></p>
<p>Alyson Stahl</p>
<p><b>Date</b></p>
<p>10/2025</p>
<p>Definition at line <b>215</b> of file <b>decenc_aec.c</b>.</p>
<p>References <b>enc_aec()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
