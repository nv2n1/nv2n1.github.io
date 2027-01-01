---
title: "misspack.c(3)"
name: "misspack-c"
section: "3"
letter: "m"
url: "/docs/linux/man/3-misspack-c/"
description: "misspack.c – Pack a data field using a complex packing algorithm as defined in the GRIB2 documention."
---

<p>misspack.c – Pack a data field using a complex packing algorithm as defined in the GRIB2 documention.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;math.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>void misspack (float *fld, g2int ndpts, g2int idrsnum, g2int *idrstmpl, unsigned char *cpack, g2int *lcpack) Pack a data field using a complex packing algorithm.</p><h2>Detailed Description</h2>
<p>Pack a data field using a complex packing algorithm as defined in the GRIB2 documention.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2000-06-21</p>
<p>Definition in file <b>misspack.c</b>.</p> <h2>Function Documentation</h2> <h3>void misspack (float * fld, <b>g2int</b> ndpts, <b>g2int</b> idrsnum, <b>g2int</b> * idrstmpl, unsigned char * cpack, <b>g2int</b> * lcpack)</h3>
<p>Pack a data field using a complex packing algorithm. This funciton supports GRIB2 complex packing templates with or without spatial differences (See Template 5.2 and Template 5.3).</p>

<p>This function fills in GRIB2 Data Representation template arrays with the appropriate values.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Contains the data values to pack
<br/>
<i>ndpts</i> The number of data values in array fld
<br/>
<i>idrsnum</i> Data Representation Template number. Must equal 2 or 3.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template 5.2 or 5.3.</p><ul> <li>0 Reference value - ignored on input, set by misspack routine.</li> <li>1 Binary Scale Factor - used on input.</li> <li>2 Decimal Scale Factor- used on input.</li> <li>6 Missing value management.</li> <li>7 Primary missing value.</li> <li>8 Secondary missing value.</li> <li>16 Order of Spatial Differencing (1 or 2).</li>
</ul>
<p><i>cpack</i> The packed data field (character*1 array). <br/> <i>lcpack</i> length of packed field cpack.</p> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2000-06-21</p>
<p>Definition at line <b>43</b> of file <b>misspack.c</b>.</p>
<p>References <b>ALOG2</b>, <b>int_power()</b>, <b>mkieee()</b>, <b>pack_gp()</b>, <b>rdieee()</b>, <b>sbit()</b>, and <b>sbits()</b>.</p>
<p>Referenced by <b>cmplxpack()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
