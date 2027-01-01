---
title: "jpcunpack_int(3)"
name: "jpcunpack_int"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jpcunpack_int/"
description: "jpcunpack.c – Unpack a data field that was packed with JPEG2000."
---

<p>jpcunpack.c – Unpack a data field that was packed with JPEG2000.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>int g2c_jpcunpackd (unsigned char *cpack, size_t len, int *idrstmpl, size_t ndpts, double *fld) Unpack JPEG2000 compressed data into an array of doubles, using info from the GRIB2 Data Representation Template 5.40 or 5.40000. int g2c_jpcunpackf (unsigned char *cpack, size_t len, int *idrstmpl, size_t ndpts, float *fld) Unpack JPEG2000 compressed data into an array of floats, using info from the GRIB2 Data Representation Template 5.40 or 5.40000. g2int jpcunpack (unsigned char *cpack, g2int len, g2int *idrstmpl, g2int ndpts, float *fld) Unpack JPEG2000 compressed data into an array of floats, using info from the GRIB2 Data Representation Template 5.40 or 5.40000. static int jpcunpack_int (unsigned char *cpack, g2int len, g2int *idrstmpl, g2int ndpts, void *fld, int fld_is_double, int verbose) Unpack JPEG2000 compressed data into an array of floats or doubles, using info from the GRIB2 Data Representation Template 5.40 or 5.40000.</p><h2>Detailed Description</h2>
<p>Unpack a data field that was packed with JPEG2000.</p>
<p>stream</p>
<p><b>Author</b></p>
<p>Stephem Gilbert</p>
<p><b>Date</b></p>
<p>2003-08-27</p>
<p>Definition in file <b>jpcunpack.c</b>.</p> <h2>Function Documentation</h2> <h3>int g2c_jpcunpackd (unsigned char * cpack, size_t len, int * idrstmpl, size_t ndpts, double * fld)</h3>
<p>Unpack JPEG2000 compressed data into an array of doubles, using info from the GRIB2 Data Representation Template 5.40 or 5.40000. This function is the V2 API version of <b>jpcunpack()</b> for doubles.</p>

<p><b>Parameters</b></p>
<p><i>cpack</i> The packed data.
<br/>
<i>len</i> The length of the packed data.
<br/>
<i>idrstmpl</i> Pointer to array of values for Data Representation Template 5.40 or 5.40000.
<br/>
<i>ndpts</i> The number of data values to unpack.
<br/>
<i>fld</i> A pointer that gets the unpacked data values as an array of double.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>2022-08-12</p>
<p>Definition at line <b>199</b> of file <b>jpcunpack.c</b>.</p>
<p>References <b>G2C_JPEG_DRS_TEMPLATE_LEN</b>, <b>jpcunpack_int()</b>, and <b>LOG</b>.</p> <h3>int g2c_jpcunpackf (unsigned char * cpack, size_t len, int * idrstmpl, size_t ndpts, float * fld)</h3>
<p>Unpack JPEG2000 compressed data into an array of floats, using info from the GRIB2 Data Representation Template 5.40 or 5.40000.</p>
<p><b>Parameters</b></p>
<p><i>cpack</i> The packed data.
<br/>
<i>len</i> The length of the packed data.
<br/>
<i>idrstmpl</i> Pointer to array of values for Data Representation Template 5.40 or 5.40000.
<br/>
<i>ndpts</i> The number of data values to unpack.
<br/>
<i>fld</i> A pointer that gets the unpacked data values as an array of float.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>2022-09-08</p>
<p>Definition at line <b>159</b> of file <b>jpcunpack.c</b>.</p>
<p>References <b>G2C_JPEG_DRS_TEMPLATE_LEN</b>, <b>jpcunpack_int()</b>, and <b>LOG</b>.</p> <h3><b>g2int</b> jpcunpack (unsigned char * cpack, <b>g2int</b> len, <b>g2int</b> * idrstmpl, <b>g2int</b> ndpts, float * fld)</h3>
<p>Unpack JPEG2000 compressed data into an array of floats, using info from the GRIB2 Data Representation Template 5.40 or 5.40000.</p>
<p><b>Parameters</b></p>
<p><i>cpack</i> The packed data.
<br/>
<i>len</i> The length of the packed data.
<br/>
<i>idrstmpl</i> Pointer to array of values for Data Representation Template 5.40 or 5.40000.
<br/>
<i>ndpts</i> The number of data values to unpack.
<br/>
<i>fld</i> A pointer that gets the unpacked data values as an array of float.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2_JPCUNPACK_MEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Stephem Gilbert</p>
<p><b>Date</b></p>
<p>2003-08-27</p>
<p>Definition at line <b>123</b> of file <b>jpcunpack.c</b>.</p>
<p>References <b>G2_JPCUNPACK_MEM</b>, <b>jpcunpack_int()</b>, and <b>LOG</b>.</p>
<p>Referenced by <b>g2c_unpack7_int()</b>.</p> <h3>int jpcunpack_int (unsigned char * cpack, <b>g2int</b> len, <b>g2int</b> * idrstmpl, <b>g2int</b> ndpts, void * fld, int fld_is_double, int verbose) [static]</h3>
<p>Unpack JPEG2000 compressed data into an array of floats or doubles, using info from the GRIB2 Data Representation Template 5.40 or 5.40000. This function is used by <b>jpcunpack()</b>, <b>g2c_jpcunpackf()</b>, and <b>g2c_jpcunpackd()</b>.</p>

<p><b>Parameters</b></p>
<p><i>cpack</i> The packed data.
<br/>
<i>len</i> The length of the packed data.
<br/>
<i>idrstmpl</i> Pointer to array of values for Data Representation Template 5.40 or 5.40000.
<br/>
<i>ndpts</i> The number of data values to unpack.
<br/>
<i>fld</i> A pointer that gets the unpacked data values.
<br/>
<i>fld_is_double</i> Non-zero if the data are to be unpacked into a double array, otherwise data will be unpacked into a float array.
<br/>
<i>verbose</i> If non-zero, error messages will be printed in case of error. Otherwise, error codes will be return but no error messages printed. Calls to the original g2c API may cause error messages to be printed in case of error. For the new g2c_ API, no error messages will be printed - instead an error code will be returned. Call <b>g2c_strerror()</b> to get the error message for any error code.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>2022-09-06</p>
<p>Definition at line <b>44</b> of file <b>jpcunpack.c</b>.</p>
<p>References <b>dec_jpeg2000()</b>, <b>G2C_ENOMEM</b>, <b>G2C_NOERROR</b>, <b>int_power()</b>, <b>LOG</b>, and <b>rdieee()</b>.</p>
<p>Referenced by <b>g2c_jpcunpackd()</b>, <b>g2c_jpcunpackf()</b>, and <b>jpcunpack()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
