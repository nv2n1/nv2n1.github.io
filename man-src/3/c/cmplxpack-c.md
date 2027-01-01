---
title: "cmplxpack.c(3)"
name: "cmplxpack-c"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmplxpack-c/"
description: "cmplxpack.c – Pack a data field using a complex packing algorithm."
---

<p>cmplxpack.c – Pack a data field using a complex packing algorithm.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'</code></pre><h3>Functions</h3><p>void cmplxpack (float *fld, g2int ndpts, g2int idrsnum, g2int *idrstmpl, unsigned char *cpack, g2int *lcpack) Pack up a data field using a complex packing algorithm.</p><h2>Detailed Description</h2>
<p>Pack a data field using a complex packing algorithm.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2004-08-27</p>
<p>Definition in file <b>cmplxpack.c</b>.</p> <h2>Function Documentation</h2> <h3>void cmplxpack (float * fld, <b>g2int</b> ndpts, <b>g2int</b> idrsnum, <b>g2int</b> * idrstmpl, unsigned char * cpack, <b>g2int</b> * lcpack)</h3>
<p>Pack up a data field using a complex packing algorithm. This function supports GRIB2 complex packing templates with or without spatial differences (i.e. DRTs 5.2 and 5.3). It also fills in GRIB2 Data Representation Template 5.2 or 5.3 with the appropriate values.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Contains the data values to pack.
<br/>
<i>ndpts</i> The number of data values in array fld
<br/>
<i>idrsnum</i> Data Representation Template number. Must equal 2 or 3.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template 5.2 or 5.3</p><ul> <li>0 Reference value - ignored on input, set by compack routine.</li> <li>1 Binary Scale Factor</li> <li>2 Decimal Scale Factor</li> <li>6 Missing value management</li> <li>7 Primary missing value</li> <li>8 Secondary missing value</li> <li>16 Order of Spatial Differencing ( 1 or 2 )</li>
</ul>
<p><i>cpack</i> The packed data field. <br/> <i>lcpack</i> length of packed field cpack. Will be set to -1 if missing value management field is not 1 or 2.</p> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2004-08-27</p>
<p>Definition at line <b>37</b> of file <b>cmplxpack.c</b>.</p>
<p>References <b>compack()</b>, and <b>misspack()</b>.</p>
<p>Referenced by <b>g2_addfield()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
