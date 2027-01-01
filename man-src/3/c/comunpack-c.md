---
title: "comunpack.c(3)"
name: "comunpack-c"
section: "3"
letter: "c"
url: "/docs/linux/man/3-comunpack-c/"
description: "comunpack.c – Unpack a data field that was packed using a complex packing algorithm as defined in the GRIB2 documention."
---

<p>comunpack.c – Unpack a data field that was packed using a complex packing algorithm as defined in the GRIB2 documention.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>int comunpack (unsigned char *cpack, g2int lensec, g2int idrsnum, g2int *idrstmpl, g2int ndpts, float *fld) Unpack a data field that was packed using a complex packing algorithm, using info from the GRIB2 Data Representation Template 5.2 or Template 5.3.</p><h2>Detailed Description</h2>
<p>Unpack a data field that was packed using a complex packing algorithm as defined in the GRIB2 documention.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-29</p>
<p>Definition in file <b>comunpack.c</b>.</p> <h2>Function Documentation</h2> <h3>int comunpack (unsigned char * cpack, <b>g2int</b> lensec, <b>g2int</b> idrsnum, <b>g2int</b> * idrstmpl, <b>g2int</b> ndpts, float * fld)</h3>
<p>Unpack a data field that was packed using a complex packing algorithm, using info from the GRIB2 Data Representation Template 5.2 or Template 5.3. Supports GRIB2 complex packing templates with or without spatial differences (i.e. DRTs 5.2 and 5.3).</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2002-10-29 Gilbert Initial 2004-12-16 Gilbert Added test (from Arthur Taylor/MDL) verifying group widths/lengths</p>

<p><b>Parameters</b></p>
<p><i>cpack</i> pointer to the packed data field.
<br/>
<i>lensec</i> length of section 7 (used for error checking).
<br/>
<i>idrsnum</i> Data Representation Template number. Must equal 2 or 3.
<br/>
<i>idrstmpl</i> pointer to the array of values for Data Representation Template 5.2 or 5.3
<br/>
<i>ndpts</i> The number of data values to unpack
<br/>
<i>fld</i> Contains the unpacked data values. Must be allocated with at least ndpts * sizeof(float) bytes before calling this routine.</p>
<p><b>Returns</b></p>
<p>0 for success, error code otherwise.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-29</p>
<p>Definition at line <b>41</b> of file <b>comunpack.c</b>.</p>
<p>References <b>gbit()</b>, <b>gbits()</b>, <b>int_power()</b>, <b>LOG</b>, and <b>rdieee()</b>.</p>
<p>Referenced by <b>g2c_unpack7_int()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
