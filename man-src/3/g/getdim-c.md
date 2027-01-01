---
title: "getdim.c(3)"
name: "getdim-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdim-c/"
description: "getdim.c – Return the dimensions and scanning mode of a grid definition."
---

<p>getdim.c – Return the dimensions and scanning mode of a grid definition.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>g2int getdim (unsigned char *csec3, g2int *width, g2int *height, g2int *iscan) Return the dimensions and scanning mode of a grid definition.</p><h2>Detailed Description</h2>
<p>Return the dimensions and scanning mode of a grid definition.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-12-11</p>
<p>Definition in file <b>getdim.c</b>.</p> <h2>Function Documentation</h2> <h3><b>g2int</b> getdim (unsigned char * csec3, <b>g2int</b> * width, <b>g2int</b> * height, <b>g2int</b> * iscan)</h3>
<p>Return the dimensions and scanning mode of a grid definition.</p>
<p><b>Parameters</b></p>
<p><i>csec3</i> Character array that contains the packed GRIB2 GDS.
<br/>
<i>width</i> x (or i) dimension of the grid. 0 if grid is not recognized.
<br/>
<i>height</i> y (or j) dimension of the grid. 0 if grid is not recognized.
<br/>
<i>iscan</i> Scanning mode (see Table 3.4). 0 of grid not recognized.</p>
<p><b>Returns</b></p>
<p>Always returns 0.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-12-11</p>
<p>Definition at line <b>27</b> of file <b>getdim.c</b>.</p>
<p>References <b>g2_unpack3()</b>.</p>
<p>Referenced by <b>g2_addfield()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
