---
title: "specpack.c(3)"
name: "specpack-c"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specpack-c/"
description: "specpack.c – Pack a spectral data field using the complex packing algorithm for spherical harmonic data."
---

<p>specpack.c – Pack a spectral data field using the complex packing algorithm for spherical harmonic data.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;math.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>void specpack (float *fld, g2int ndpts, g2int JJ, g2int KK, g2int MM, g2int *idrstmpl, unsigned char *cpack, g2int *lcpack) Pack a spectral data field using the complex packing algorithm for spherical harmonic data as defined in the GRIB2 Data Representation Template 5.51.</p><h2>Detailed Description</h2>
<p>Pack a spectral data field using the complex packing algorithm for spherical harmonic data.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-12-19</p>
<p>Definition in file <b>specpack.c</b>.</p> <h2>Function Documentation</h2> <h3>void specpack (float * fld, <b>g2int</b> ndpts, <b>g2int</b> JJ, <b>g2int</b> KK, <b>g2int</b> MM, <b>g2int</b> * idrstmpl, unsigned char * cpack, <b>g2int</b> * lcpack)</h3>
<p>Pack a spectral data field using the complex packing algorithm for spherical harmonic data as defined in the GRIB2 Data Representation Template 5.51.</p>
<p><b>Parameters</b></p>
<p><i>fld</i> Contains the data values to be packed.
<br/>
<i>ndpts</i> The number of data values to pack.
<br/>
<i>JJ</i> J - pentagonal resolution parameter.
<br/>
<i>KK</i> K - pentagonal resolution parameter.
<br/>
<i>MM</i> M - pentagonal resolution parameter.
<br/>
<i>idrstmpl</i> Contains the array of 10 values for [Data Representation Template 5.51](https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_temp5-51.shtml).
<br/>
<i>cpack</i> Pointer that gets the packed data field. Must be allocated by caller.
<br/>
<i>lcpack</i> length of packed field cpack.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-12-19</p>
<p>Definition at line <b>33</b> of file <b>specpack.c</b>.</p>
<p>References <b>mkieee()</b>, and <b>simpack()</b>.</p>
<p>Referenced by <b>g2_addfield()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
