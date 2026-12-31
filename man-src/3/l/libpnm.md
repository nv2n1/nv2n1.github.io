---

title: "libpnm(3)"
name: "libpnm"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpnm/"
description: "libpnm – libnetpbm functions to read and write PNM image files"
---

<p>libpnm – libnetpbm functions to read and write PNM image files</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netpbm/pnm.h&gt;
void pnm_init( int *argcP, char *argv[] );
xel ** pnm_allocarray( int cols, int rows);
xel * pnm_allocrow( int cols);
void pnm_freearray( xel **xels, int rows);
void pnm_freerow( xel *xelrow);
void pnm_readpnminit( FILE *fp, int *colsP, int *rowsP, xelval *maxvalP, int *formatP );
void pnm_readpnmrow( FILE *fp, xel *xelrow, int cols, xelval maxval, int format );
xel ** pnm_readpnm( FILE *fp, int *colsP, int *rowsP, xelval *maxvalP, int* formatP );
void pnm_writepnminit( FILE * fp , int cols, int rows, xelval maxval, int format, int forceplain);
void pnm_writepnmrow( FILE *fp, xel *xelrow, int cols, xelval maxval, int format, int forceplain );
void pnm_writepnm( FILE *fp, xel ** xels, int cols, int rows, xelval maxval, int format, int forceplain );
void pnm_nextimage(FILE * file,
int * const eofP);
void pnm_check( FILE * file, const enum pm_check_type check_type, const int format, const int cols, const int rows, const xelval maxval, enum pm_check_code *retvalP);
void pnm_promoteformatrow( xel *xelrow, int cols, xelval maxval, int format, xelval newmaxval, int newformat);
void pnm_promoteformat( xel **xels, int cols, xelval maxval, int format, xelval newmaxval, int newformat);
xel pnm_whitexel( xelval maxval, int format);
xel pnm_blackxel( xelval maxval, int format);
void pnm_invertxel( xel *x, xelval maxval, int format);
xel pnm_backgroundxelrow( xel *xelrow, int cols, xelval maxval, int format);
xel pnm_backgroundxel( xel **xels, int cols, int rows, xelval maxval, int format);
typedef ... xelval;
typedef ... xel;
#define PNM_ASSIGN1(x,v) ...
#define PNM_GET1(x) ...
#define PNM_EQUAL(x,y) ...
#define PNM_FORMAT_TYPE(format) ...</code></pre><h2>DESCRIPTION</h2>
<p>These library functions are part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>

 <h3>TYPES AND CONSTANTS</h3>
<p>Each <b>xel</b> contains three <b>xelval</b>s, each of which should contain only the values between <b>0</b> and <b>PNM_MAXMAXVAL</b>, inclusive.</p>
 <h3>XEL MANIPULATIONS</h3>
<p>The <b>PNM_GET1</b> macro extracts a single value from an xel, when ou know it's from a PBM or PGM file. When it's from a PPM file, use <b>PPM_GETR()</b>, <b>PPM_GETG()</b>, and <b>PPM_GETB()</b>.</p>
<p>The <b>PNM_ASSIGN1</b> macro assigns a single value to an xel, when you know it's from a PBM or PGM file. When it's from a PPM file, use <b>PPM_ASSIGN</b>.</p>
<p>The <b>PNM_EQUAL</b> macro checks two xels for equality. The <b>PNM_FORMAT_TYPE</b> macro computes a format type code from a format code. The format types are PBM, PGM, PPM, and PAM. But note that PBM, PGM, and PPM each are two different formats: a plain one and a raw one. So there are four format types, but seven formats. <b>PNM_FORMAT_TYPE</b> does not work on the PAM format code.</p>
<p><b>pnm_whitexel()</b> and <b>pnm_blackxel()</b> return a white or black xel, respectively, for the given <i>maxval</i> and <i>format</i>.</p>
<p><b>pnm_invertxel()</b> inverts an xel.</p>
 <h3>INITIALIZATION</h3>
<p><b>pnm_init()</b> is obsolete (at least since Netpbm 9.25 (March 2002)). Use <b>pm_proginit()</b> instead.</p>
<p><b>pnm_init()</b> is identical to <b>pm_proginit</b>.</p>
 <h3>MEMORY MANAGEMENT</h3>
<p><b>pnm_allocarray()</b> allocates space for an array of xels. <b>pnm_freearray()</b> frees an array space allocated by <b>pnm_allocarray()</b> or <b>pnm_readpnm()</b>.</p>
<p><b>pnm_allocrow()</b> allocates space for a row of a PNM image. <b>pnm_freerow()</b> frees it.</p>

 <h3>READING PNM FILES</h3>
<p><b>pnm_readpnminit()</b> is similar to <b>pnm_readpaminit()</b>, but reads only PNM images and has a different parameter list.</p>
<p><b>pnm_readpnmrow()</b> is similar to <b>pnm_readpamrow()</b> but only works on PNM images and has a different parameter list and returns the row as an array of xels instead of tuples.</p>
<p><b>pnm_readpnm()</b> is similar to <b>pnm_readpam()</b> except that it reads only PNM images and uses a different parameter list and returns an array of rows such that <b>pnm_readpnmrow()</b> would return rather than such that <b>pnm_readpamrow()</b> would return.</p>

 <h3>WRITING FILES</h3>
<p><b>pnm_writepnminit()</b> is similar to <b>pnm_writepaminit()</b> except that it can write only a PNM header and has a different parameter list.</p>
<p><i>forceplain</i> is a binary value. True (nonzero) means to write the image in the plain (ASCII) version of the selected format. False (zero) means to write it in the raw (binary) version of the selected format. See <b>PNM format specification</b>(1).</p>
<p><b>pnm_writepnmrow()</b> is similar to <b>pnm_writepamrow()</b> except that it works only on PNM images and has a different parameter list and takes an array of xels instead of an array of tuples. See the description of <i>forceplain </i> above.</p>
<p><b>pnm_writepnm()</b> is similar to <b>pnm_writepam()</b> except that it works only on PNM image, has a different parameter list, and takes an array of rows of xels instead of an array of rows of tuples. See the description of <i>forceplain</i> above.</p>

 <h3>FORMAT PROMOTION</h3>
<p><b>pnm_promoteformatrow()</b> promotes a row of xels from one maxval and format to a new set. Use this when you are combining multiple anymaps of different types - just take the maximum of the maxvals and the maximum of the formats, and promote them all to that.</p>
<p><b>pnm_promoteformat()</b> promotes an entire anymap.</p>
 <h3>MISCELLANEOUS</h3>
<p><b>pnm_nextimage()</b> positions a PNM input file to the next image in it (so that a subsequent <b>pnm_readpnminit()</b> reads its header).</p>
<p><b>pnm_nextimage()</b> is analogous to <b>pbm_nextimage()</b>, but works on PPM, PGM, and PBM files.</p>
<p> <br/> <b>pnm_check()</b> is similar to <b>pnm_checkpam()</b> except it works only on PNM images.</p>
<p><b>pnm_check()</b> is identical to <b>ppm_check()</b>.</p>
<p><b>pnm_backgroundxelrow()</b> figures out an appropriate background xel based on the row of xels <i>xelrow</i>, which is <i>cols</i> xels wide, has maxval <i>maxval</i>, and represents an image with format <i>format</i>.</p>
<p>This estimate works best when the row is the top or bottom row of the image.</p>
<p><b>pnm_backgroundxel()</b> does the same thing as <b>pnm_backgroundxelrow()</b>, except based on an entire image instead of just one row. This tends to do a slightly better job than <b>pnmbackgroundxelrow()</b>.</p>
 <h2>SEE ALSO</h2>
<p><b>Libnetpbm</b>(1), <b>Libnetpbm User's Guide</b>(1), <b>Libnetpbm Directory</b>(1), <b>pbm</b>(1), <b>pgm</b>(1), <b>ppm</b>(1), <b>pam</b>(1), <b>libpbm</b>(1), <b>libpgm</b>(1), <b>libppm</b>(1)</p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 1989, 1991 by Tony Hansen and Jef Poskanzer.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/libpnm.html</b></dd>
</dl>
