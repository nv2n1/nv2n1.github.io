---
title: "simpack.c(3)"
name: "simpack-c"
section: "3"
letter: "s"
url: "/docs/linux/man/3-simpack-c/"
description: "simpack.c – Pack a data field using the simple packing algorithm."
---

<p>simpack.c – Pack a data field using the simple packing algorithm.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;math.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>void simpack (float *fld, g2int ndpts, g2int *idrstmpl, unsigned char *cpack, g2int *lcpack) Packs a data field using the simple packing algorithm.</p><h2>Detailed Description</h2>
<p>Pack a data field using the simple packing algorithm.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-11-06</p>
<p>Definition in file <b>simpack.c</b>.</p> <h2>Function Documentation</h2> <h3>void simpack (float * fld, <b>g2int</b> ndpts, <b>g2int</b> * idrstmpl, unsigned char * cpack, <b>g2int</b> * lcpack)</h3>
<p>Packs a data field using the simple packing algorithm. This function also fills in GRIB2 Data Representation Template 5.0 with the appropriate values.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Contains the data values to pack.
<br/>
<i>ndpts</i> The number of data values in array fld.
<br/>
<i>idrstmpl</i> Contains the array of values for [Data Representation Template 5.0](https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_temp5-0.shtml).</p><ul> <li>0 Reference value - ignored on input - set by simpack routine.</li> <li>1 Binary Scale Factor - unchanged from input.</li> <li>2 Decimal Scale Factor - unchanged from input.</li> <li>3 Number of bits used to pack data, if value is &gt; 0 and &lt;= 31. If this input value is 0 or outside above range then the num of bits is calculated based on given data and scale factors.</li> <li>4 Original field type - currently ignored on input. Data values assumed to be reals. Set to 0 by simpack routine.</li>
</ul>
<p><i>cpack</i> The packed data field <br/> <i>lcpack</i> length of packed field starting at cpack.</p> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-11-06</p>
<p>Definition at line <b>36</b> of file <b>simpack.c</b>.</p>
<p>References <b>ALOG2</b>, <b>int_power()</b>, <b>LOG</b>, <b>mkieee()</b>, <b>sbit()</b>, and <b>sbits()</b>.</p>
<p>Referenced by <b>g2_addfield()</b>, and <b>specpack()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
