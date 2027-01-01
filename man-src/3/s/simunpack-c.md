---
title: "simunpack.c(3)"
name: "simunpack-c"
section: "3"
letter: "s"
url: "/docs/linux/man/3-simunpack-c/"
description: "simunpack.c – Unpack a data field that was packed using a simple packing algorithm."
---

<p>simunpack.c – Unpack a data field that was packed using a simple packing algorithm.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>g2int simunpack (unsigned char *cpack, g2int *idrstmpl, g2int ndpts, float *fld) Unpack a data field that was packed using a simple packing algorithm, using info from the GRIB2 Data Representation Template 5.0.</p><h2>Detailed Description</h2>
<p>Unpack a data field that was packed using a simple packing algorithm.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-29</p>
<p>Definition in file <b>simunpack.c</b>.</p> <h2>Function Documentation</h2> <h3><b>g2int</b> simunpack (unsigned char * cpack, <b>g2int</b> * idrstmpl, <b>g2int</b> ndpts, float * fld)</h3>
<p>Unpack a data field that was packed using a simple packing algorithm, using info from the GRIB2 Data Representation Template 5.0.</p>
<p><b>Parameters</b></p>
<p><i>cpack</i> pointer to the packed data field.
<br/>
<i>idrstmpl</i> pointer to the array of values for Data Representation Template 5.0.
<br/>
<i>ndpts</i> The number of data values to unpack.
<br/>
<i>fld</i> A pointer that gets the unpacked data values. fld must be allocated with at least ndpts * sizeof(float) bytes before calling this routine.</p>
<p><b>Returns</b></p>
<p>0 for success, error code otherwise.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-29</p>
<p>Definition at line <b>28</b> of file <b>simunpack.c</b>.</p>
<p>References <b>G2_JPCUNPACK_MEM</b>, <b>G2_NO_ERROR</b>, <b>gbits()</b>, <b>int_power()</b>, <b>LOG</b>, and <b>rdieee()</b>.</p>
<p>Referenced by <b>g2c_unpack7_int()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
