---
title: "specunpack.c(3)"
name: "specunpack-c"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specunpack-c/"
description: "specunpack.c – Unpack a spectral data field that was packed using the complex packing algorithm for spherical harmonic data."
---

<p>specunpack.c – Unpack a spectral data field that was packed using the complex packing algorithm for spherical harmonic data.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;math.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>g2int specunpack (unsigned char *cpack, g2int *idrstmpl, g2int ndpts, g2int JJ, g2int KK, g2int MM, float *fld) Unpack a spectral data field that was packed using the complex packing algorithm for spherical harmonic data as defined in the GRIB2 documention, using info from the GRIB2 Data Representation Template 5.51.</p><h2>Detailed Description</h2>
<p>Unpack a spectral data field that was packed using the complex packing algorithm for spherical harmonic data.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2000-06-21</p>
<p>Definition in file <b>specunpack.c</b>.</p> <h2>Function Documentation</h2> <h3><b>g2int</b> specunpack (unsigned char * cpack, <b>g2int</b> * idrstmpl, <b>g2int</b> ndpts, <b>g2int</b> JJ, <b>g2int</b> KK, <b>g2int</b> MM, float * fld)</h3>
<p>Unpack a spectral data field that was packed using the complex packing algorithm for spherical harmonic data as defined in the GRIB2 documention, using info from the GRIB2 Data Representation Template 5.51.</p>
<p><b>Parameters</b></p>
<p><i>cpack</i> pointer to the packed data field.
<br/>
<i>idrstmpl</i> pointer to the array of values for Data Representation Template 5.51.
<br/>
<i>ndpts</i> The number of data values to unpack (real and imaginary parts).
<br/>
<i>JJ</i> pentagonal resolution parameter.
<br/>
<i>KK</i> pentagonal resolution parameter.
<br/>
<i>MM</i> pentagonal resolution parameter.
<br/>
<i>fld</i> Contains the unpacked data values. fld must be allocated with at least ndpts * sizeof(float) bytes before calling this routine.</p>
<p><b>Returns</b></p>
<p>0 for success, -3 for wrong type.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2000-06-21</p>
<p>Definition at line <b>35</b> of file <b>specunpack.c</b>.</p>
<p>References <b>G2_NO_ERROR</b>, <b>G2_SPECUNPACK_TYPE</b>, <b>gbits()</b>, <b>int_power()</b>, and <b>rdieee()</b>.</p>
<p>Referenced by <b>g2c_unpack7_int()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
