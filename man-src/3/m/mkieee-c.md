---
title: "mkieee.c(3)"
name: "mkieee-c"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mkieee-c/"
description: "mkieee.c – Store a list of real values in 32-bit IEEE floating point format."
---

<p>mkieee.c – Store a list of real values in 32-bit IEEE floating point format.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;math.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>void mkieee (float *a, g2int *rieee, g2int num) Store a list of real values in 32-bit IEEE floating point format.</p><h2>Detailed Description</h2>
<p>Store a list of real values in 32-bit IEEE floating point format.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-29</p>
<p>Definition in file <b>mkieee.c</b>.</p> <h2>Function Documentation</h2> <h3>void mkieee (float * a, <b>g2int</b> * rieee, <b>g2int</b> num)</h3>
<p>Store a list of real values in 32-bit IEEE floating point format.</p>
<p><b>Parameters</b></p>
<p><i>a</i> Input array of floating point values.
<br/>
<i>num</i> Number of floating point values to convert.
<br/>
<i>rieee</i> Output array of data values in 32-bit IEEE format stored in <b>g2int</b> integer array. rieee must be allocated with at least 4*num bytes of memory before calling this function.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-29</p>
<p>Definition at line <b>22</b> of file <b>mkieee.c</b>.</p>
<p>References <b>int_power()</b>.</p>
<p>Referenced by <b>aecpack_int()</b>, <b>compack()</b>, <b>g2_addfield()</b>, <b>jpcpack_int()</b>, <b>misspack()</b>, <b>pngpack_int()</b>, <b>simpack()</b>, and <b>specpack()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
