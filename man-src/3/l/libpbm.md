---

title: "libpbm(3)"
name: "libpbm"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpbm/"
description: "libpbm – libnetpbm functions to read and write PBM image files"
---

<p>libpbm – libnetpbm functions to read and write PBM image files</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netpbm/pbm.h&gt;
bit **pbm_allocarray(int cols, int rows);
bit *pbm_allocrow(int cols);
pbm_freearray(bit **bits, int rows);
pbm_freerow(bit *bitrow);
void pbm_readpbminit(FILE * fp, int *colsP, int *rowsP, int *formatP);
void pbm_readpbmrow(FILE * fp, bit *bitrow, int cols, int format);
void pbm_readpbmrow_packed(FILE * fp, unsigned char * const packed_bits, const int cols, const int format);
void bit** pbm_readpbm(FILE * fp, int *colsP, int *rowsP);
void pbm_writepbminit(FILE * fp, int cols, int rows, int forceplain);
void pbm_writepbmrow(FILE * fp, bit *bitrow, int cols, int forceplain);
void pbm_writepbmrow_packed(FILE * fp, unsigned char * const packed_bits, const int cols, const int forceplain);
void pbm_writepbm(FILE * fp, bit **bits, int cols, int rows, int forceplain);
#define pbm_packed_bytes(cols) ...
void pbm_nextimage( FILE *file, int * const eofP);
void pbm_check( FILE * file, const enum pm_check_type check_type, const int format, const int cols, const int rows, enum pm_check_code * const retval);</code></pre><h2>DESCRIPTION</h2>
<p>These library functions are part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
 <h3>TYPES AND CONSTANTS</h3>
<p><b>typedef ... bit;</b></p>
<p><b>#define PBM_WHITE ...</b></p>
<p><b>#define PBM_BLACK ...</b></p>
<p>Each <b>bit</b> should contain only the values of <b>PBM_WHITE</b> or <b>PBM_BLACK</b>.</p>
<p><b>#define PBM_FORMAT ...</b></p>
<p><b>#define RPBM_FORMAT ...</b></p>
<p><b>#define PBM_TYPE PBM_FORMAT</b></p>
<p><b>#define </b> <b>PBM_FORMAT_TYPE(</b><i>f</i><b>) ...</b></p>
<p>These are for distinguishing different file formats and types.</p>
 <h3>INITIALIZATION</h3>
<p><b>pbm_init()</b> is obsolete (at least since Netpbm 9.25 (March 2002)). Use <b>pm_proginit()</b> instead.</p>
<p><b>pbm_init()</b> is identical to <b>pm_proginit</b>.</p>
 <h3>MEMORY MANAGEMENT</h3>
<p><b>pbm_allocarray()</b> allocates an array of bits. <b>pbm_allocrow()</b> allocates a row of the given number of bits. <b>pbm_freearray()</b> frees the array allocated with <b>pbm_allocarray()</b> containing the given number of rows. <b>pbm_freerow()</b> frees a row of bits.</p>

 <h3>READING PBM IMAGE FILES</h3>
<p><b>pbm_readpbminit()</b> reads the header from a PBM image in a PBM file, filling in the rows, cols and format variables. <b>pbm_readpbmrow()</b> reads a row of bits into the <i>bitrow </i> array. Format and cols were filled in by <b>pbm_readpbminit()</b>.</p>
<p><b>pbm_readpbmrow_packed()</b> is like <b>pbm_readpbmrow()</b> except instead of returning a <b>bits</b> array, it returns an array <i>packed_bits</i> of bytes with the pixels of the image row packed into them. The pixels are in order from left to right across the row and from the beginning of the array to the end. Within a byte, the bits are in order from the most significant bit to the least significant bit. If the number of pixels in the row is not a multiple of 8, the last byte returned is padded on the least significant bit side with undefined bits. White is represented by a <b>PBM_WHITE</b> bit; black by <b>PBM_BLACK</b>.</p>
<p><b>pbm_readpbm()</b> reads an entire bitmap file into memory, returning the allocated array and filling in the rows and cols variables. This function combines <b>pbm_readpbminit()</b>, <b>pbm_allocarray()</b> and <b>pbm_readpbmrow()</b>.</p>
<p><b>pbm_readpbminit()</b> and <b>pbm_readpbm</b> abort the program with a message to Standard Error if the PBM image header is not syntactically valid, including if it contains a number too large to be processed using the system's normal data structures (to wit, a number that won't fit in a C 'int').</p>
<p><b>ppm_readppminit()</b> and <b>ppm_readppm</b> abort the program with a message to Standard Error if the PPM image header is not syntactically valid, including if it contains a number too large to be processed using the system's normal data structures (to wit, a number that won't fit in a C 'int').</p>
 <h3>WRITING PBM IMAGE FILES</h3>
<p><b>pbm_writepbminit()</b> writes the header for a PBM image in a PBM file. <i>forceplain</i> is a boolean value specifying that a plain format (text) file to be written, as opposed to a raw format (binary) one. <b>pbm_writepbmrow()</b> writes a row to a PBM file. <b>pbm_writepbmrow_packed()</b> is the same as <b>pbm_writepbmrow()</b> except that you supply the row to write as an array of bytes packed with bits instead of as a <b>bits</b> array. The format of <i>packed_bits </i> is the same as that returned by <b>pbm_readpbmrow()</b>.</p>
<p><b>pbm_writepbm()</b> writes the header and all data for a PBM image to a PBM file. This function combines <b>pbm_writepbminit()</b> and <b>pbm_writepbmrow()</b>.</p>
 <h3>MISCELLANEOUS</h3>
<p><b>pbm_nextimage()</b> positions a PBM input file to the next image in it (so that a subsequent <b>pbm_readpbminit()</b> reads its header).</p>
<p>Immediately before a call to <b>pbm_nextimage()</b>, the file must be positioned either at its beginning (i.e. nothing has been read from the file yet) or just after an image (i.e. as left by a <b>pbm_readpbmrow() </b> of the last row in the image).</p>
<p>Note that in the raw PNM and PAM format, the next image always starts immediately after the previous image, so all <b>pbm_nextimage()</b> really does is test whether there is a next image or the file is positioned at end-of-file. In plain PNM, though, there may be white space between images.</p>
<p>If <b>pbm_nextimage() </b> successfully positions to the next image, it returns <b>*</b><i>eofP</i> false (0). If there is no next image in the file, it returns <b>*</b><i>eofP</i> true . If it can't position or determine the file status because of a file error, it throws an error .</p>
<p><b>pbm_check()</b> checks for the common file integrity error where the file is the wrong size to contain all the image data. <b>pbm_check()</b> assumes the file is positioned after an image header (as if <b>pbm_readpbminit() </b> was the last operation on the file). It checks the file size to see if the number of bytes left in the file are the number required to contain the image raster. If the file is too short, <b>pbm_check()</b> causes the program t throws an error . Otherwise, it returns one of the following values (enumerations of the <b>enum</b> <b>pm_check_code</b> type) as <b>*</b><i>retval</i>:</p>

<dl> 
<dt><b>PM_CHECK_OK</b></dt> 
<dd>The file's size is exactly what is required to hold the image raster.  </dd> 
<dt><b>PM_CHECK_UNKNOWN_TYPE</b></dt> 
<dd><i>format</i> is not a format whose size <b>pbm_check()</b> can anticipate. The only format with which <b>pbm_check()</b> can deal is raw PBM format.  </dd> 
<dt><b>PM_CHECK_TOO_LONG</b></dt> 
<dd>The file is longer than it needs to be to contain the image raster. The extra data might be another image.  </dd> 
<dt><b>PM_CHECK_UNCHECKABLE</b></dt> 
<dd>The file is not a kind that has a predictable size, so there is no simple way for <b>pbm_check()</b> to know if it is the right size. Only a regular file has predictable size. A pipe is a common example of a file that does not.   </dd>
</dl>
<p><i>check_type</i> must have the value <b>PM_CHECK_BASIC </b> (an enumerated value of the <b>pm_check_type</b> enumerated type). Otherwise, the effect of <b>pbm_check()</b> is unpredictable. This argument exists for future backward compatible expansion of the function of <b>pbm_check()</b>.</p>
 <h2>SEE ALSO</h2>
<p><b>libpgm</b>(1), <b>libppm</b>(1), <b>libpnm</b>(1), <b>pbm</b>(1)</p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 1989, 1991 by Tony Hansen and Jef Poskanzer.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/libpbm.html</b></dd>
</dl>
