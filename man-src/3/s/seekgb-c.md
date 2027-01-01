---
title: "seekgb.c(3)"
name: "seekgb-c"
section: "3"
letter: "s"
url: "/docs/linux/man/3-seekgb-c/"
description: "seekgb.c – Search a file for the next GRIB message."
---

<p>seekgb.c – Search a file for the next GRIB message.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>void seekgb (FILE *lugb, g2int iseek, g2int mseek, g2int *lskip, g2int *lgrib) Search a file for the next GRIB Message.</p><h2>Detailed Description</h2>
<p>Search a file for the next GRIB message.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-28</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2002-10-28 GILBERT Modified from Iredell's skgb subroutine 2009-01-16 VUONG Changed lskip to 4 instead of sizof(g2int) 2022-09-11 Hartnett Added g2c_seekgb() function.</p>
<p>Definition in file <b>seekgb.c</b>.</p> <h2>Function Documentation</h2> <h3>void seekgb (FILE * lugb, <b>g2int</b> iseek, <b>g2int</b> mseek, <b>g2int</b> * lskip, <b>g2int</b> * lgrib)</h3>
<p>Search a file for the next GRIB Message. The search is done starting at byte offset iseek of the file referenced by lugb for mseek bytes at a time. If found, the starting position and length of the message are returned in lskip and lgrib, respectively. The search is terminated when an EOF or I/O error is encountered.</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2002-10-28 GILBERT Modified from Iredell's skgb subroutine 2009-01-16 VUONG Changed lskip to 4 instead of sizof(g2int)</p>

<p><b>Parameters</b></p>
<p><i>lugb</i> FILE pointer for the file to search. File must be opened before this routine is called.
<br/>
<i>iseek</i> The number of bytes in the file to skip before search.
<br/>
<i>mseek</i> The maximum number of bytes to search at a time (must be at least 16, but larger numbers like 4092 will result in better perfomance).
<br/>
<i>lskip</i> Pointer that gets the number of bytes to skip from the beggining of the file to where the GRIB message starts.
<br/>
<i>lgrib</i> Pointer that gets the number of bytes in message (set to 0, if no message found).</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-28</p>
<p>Definition at line <b>46</b> of file <b>seekgb.c</b>.</p>
<p>References <b>BYTE</b>, <b>gbit()</b>, and <b>LOG</b>.</p>
<p>Referenced by <b>g2c_get_msg()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
