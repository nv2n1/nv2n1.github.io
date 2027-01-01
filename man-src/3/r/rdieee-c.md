---
title: "rdieee.c(3)"
name: "rdieee-c"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdieee-c/"
description: "rdieee.c – Read a list of real values in 32-bit IEEE floating point format."
---

<p>rdieee.c – Read a list of real values in 32-bit IEEE floating point format.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'</code></pre><h3>Functions</h3><p>void rdieee (g2int *rieee, float *a, g2int num) Read a list of real values in 32-bit IEEE floating point format.</p><h2>Detailed Description</h2>
<p>Read a list of real values in 32-bit IEEE floating point format.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-25</p>
<p>Definition in file <b>rdieee.c</b>.</p> <h2>Function Documentation</h2> <h3>void rdieee (<b>g2int</b> * rieee, float * a, <b>g2int</b> num)</h3>
<p>Read a list of real values in 32-bit IEEE floating point format.</p>
<p><b>Parameters</b></p>
<p><i>rieee</i> <b>g2int</b> array of floating point values in 32-bit IEEE format.
<br/>
<i>num</i> Number of floating point values to convert.
<br/>
<i>a</i> float array of real values. a must be allocated with at least 4*num bytes of memory before calling this function.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-25</p>
<p>Definition at line <b>20</b> of file <b>rdieee.c</b>.</p>
<p>References <b>int_power()</b>.</p>
<p>Referenced by <b>aecunpack_int()</b>, <b>comunpack()</b>, <b>g2_miss()</b>, <b>g2_unpack4()</b>, <b>g2c_unpack7_int()</b>, <b>jpcunpack_int()</b>, <b>misspack()</b>, <b>pngunpack_int()</b>, <b>simunpack()</b>, and <b>specunpack()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
