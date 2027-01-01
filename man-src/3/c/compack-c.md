---
title: "compack.c(3)"
name: "compack-c"
section: "3"
letter: "c"
url: "/docs/linux/man/3-compack-c/"
description: "compack.c – Pack a data field using a complex packing algorithm."
---

<p>compack.c – Pack a data field using a complex packing algorithm.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;math.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>void compack (float *fld, g2int ndpts, g2int idrsnum, g2int *idrstmpl, unsigned char *cpack, g2int *lcpack) Pack a data field using a complex packing algorithm.</p><h2>Detailed Description</h2>
<p>Pack a data field using a complex packing algorithm.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-11-07</p>
<p>Definition in file <b>compack.c</b>.</p> <h2>Function Documentation</h2> <h3>void compack (float * fld, <b>g2int</b> ndpts, <b>g2int</b> idrsnum, <b>g2int</b> * idrstmpl, unsigned char * cpack, <b>g2int</b> * lcpack)</h3>
<p>Pack a data field using a complex packing algorithm. This function supports GRIB2 complex packing templates with or without spatial differences (i.e. DRTs 5.2 and 5.3). It also fills in GRIB2 Data Representation Template 5.2 or Template 5.3 with the appropriate values.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Contains the data values to pack.
<br/>
<i>ndpts</i> The number of data values in array fld.
<br/>
<i>idrsnum</i> Data Representation Template number. Must equal 2 or 3.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template 5.2 or 5.3.</p><ul> <li>0 Reference value - ignored on input, set my <b>compack()</b>.</li> <li>1 Binary Scale Factor</li> <li>2 Decimal Scale Factor</li> <li>6 Missing value management</li> <li>7 Primary missing value</li> <li>8 Secondary missing value</li> <li>16 Order of Spatial Differencing (1 or 2)</li>
</ul>
<p><i>cpack</i> The packed data field. <br/> <i>lcpack</i> length of packed field cpack.</p> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-11-07</p>
<p>Definition at line <b>42</b> of file <b>compack.c</b>.</p>
<p>References <b>ALOG2</b>, <b>int_power()</b>, <b>mkieee()</b>, <b>pack_gp()</b>, <b>sbit()</b>, and <b>sbits()</b>.</p>
<p>Referenced by <b>cmplxpack()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
