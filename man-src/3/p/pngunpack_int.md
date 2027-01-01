---
title: "pngunpack_int(3)"
name: "pngunpack_int"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pngunpack_int/"
description: "pngunpack.c – Unpack data packed with PNG compression."
---

<p>pngunpack.c – Unpack data packed with PNG compression.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>int g2c_pngunpackd (unsigned char *cpack, size_t len, int *idrstmpl, size_t ndpts, double *fld) This subroutine unpacks a data field that was packed into a PNG image format using info from the GRIB2 Data Representation Template 5.41 or 5.40010. int g2c_pngunpackf (unsigned char *cpack, size_t len, int *idrstmpl, size_t ndpts, float *fld) This subroutine unpacks a data field that was packed into a PNG image format using info from the GRIB2 Data Representation Template 5.41 or 5.40010. g2int pngunpack (unsigned char *cpack, g2int len, g2int *idrstmpl, g2int ndpts, float *fld) This subroutine unpacks a data field that was packed into a PNG image format using info from the GRIB2 Data Representation Template 5.41 or 5.40010. static int pngunpack_int (unsigned char *cpack, g2int len, g2int *idrstmpl, g2int ndpts, void *fld, int fld_is_double, int verbose) Unpack a data field that was packed into a PNG image format using info from the GRIB2 Data Representation Template 5.41 or 5.40010.</p><h2>Detailed Description</h2>
<p>Unpack data packed with PNG compression.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2003-08-27</p>
<p>Definition in file <b>pngunpack.c</b>.</p> <h2>Function Documentation</h2> <h3>int g2c_pngunpackd (unsigned char * cpack, size_t len, int * idrstmpl, size_t ndpts, double * fld)</h3>
<p>This subroutine unpacks a data field that was packed into a PNG image format using info from the GRIB2 Data Representation Template 5.41 or 5.40010.</p>
<p><b>Parameters</b></p>
<p><i>cpack</i> The packed data field (character*1 array).
<br/>
<i>len</i> length of packed field cpack().
<br/>
<i>idrstmpl</i> Pointer to array of values for Data Representation Template 5.41 or 5.40010.
<br/>
<i>ndpts</i> The number of data values to unpack.
<br/>
<i>fld</i> Contains the unpacked data values.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No Error.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Aug 8, 2022</p>
<p>Definition at line <b>188</b> of file <b>pngunpack.c</b>.</p>
<p>References <b>G2C_PNG_DRS_TEMPLATE_LEN</b>, and <b>pngunpack_int()</b>.</p> <h3>int g2c_pngunpackf (unsigned char * cpack, size_t len, int * idrstmpl, size_t ndpts, float * fld)</h3>
<p>This subroutine unpacks a data field that was packed into a PNG image format using info from the GRIB2 Data Representation Template 5.41 or 5.40010.</p>
<p><b>Parameters</b></p>
<p><i>cpack</i> The packed data field (character*1 array).
<br/>
<i>len</i> length of packed field cpack().
<br/>
<i>idrstmpl</i> Pointer to array of values for Data Representation Template 5.41 or 5.40010.
<br/>
<i>ndpts</i> The number of data values to unpack.
<br/>
<i>fld</i> Contains the unpacked data values.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No Error.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Sep 8, 2022</p>
<p>Definition at line <b>156</b> of file <b>pngunpack.c</b>.</p>
<p>References <b>G2C_PNG_DRS_TEMPLATE_LEN</b>, and <b>pngunpack_int()</b>.</p> <h3><b>g2int</b> pngunpack (unsigned char * cpack, <b>g2int</b> len, <b>g2int</b> * idrstmpl, <b>g2int</b> ndpts, float * fld)</h3>
<p>This subroutine unpacks a data field that was packed into a PNG image format using info from the GRIB2 Data Representation Template 5.41 or 5.40010.</p>
<p><b>Parameters</b></p>
<p><i>cpack</i> The packed data field (character*1 array).
<br/>
<i>len</i> length of packed field cpack().
<br/>
<i>idrstmpl</i> Pointer to array of values for Data Representation Template 5.41 or 5.40010.
<br/>
<i>ndpts</i> The number of data values to unpack.
<br/>
<i>fld</i> Contains the unpacked data values.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2_JPCUNPACK_MEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2003-08-27</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p>Definition at line <b>126</b> of file <b>pngunpack.c</b>.</p>
<p>References <b>G2_JPCUNPACK_MEM</b>, <b>G2C_ENOMEM</b>, and <b>pngunpack_int()</b>.</p>
<p>Referenced by <b>g2c_unpack7_int()</b>.</p> <h3>int pngunpack_int (unsigned char * cpack, <b>g2int</b> len, <b>g2int</b> * idrstmpl, <b>g2int</b> ndpts, void * fld, int fld_is_double, int verbose) [static]</h3>
<p>Unpack a data field that was packed into a PNG image format using info from the GRIB2 Data Representation Template 5.41 or 5.40010.</p>
<p><b>Parameters</b></p>
<p><i>cpack</i> The packed data field (character*1 array).
<br/>
<i>len</i> The length of packed field cpack().
<br/>
<i>idrstmpl</i> Pointer to array of values for Data Representation Template 5.41 or 5.40010.
<br/>
<i>ndpts</i> The number of data values to unpack.
<br/>
<i>fld</i> Pointer that will get the unpacked data values.
<br/>
<i>fld_is_double</i> If non-zero, then fld will get data as double, otherwise float.
<br/>
<i>verbose</i> If non-zero, error messages will be printed in case of error. Otherwise, error codes will be return but no error messages printed. Calls to the original g2c API may cause error messages to be printed in case of error. For the new g2c_ API, no error messages will be printed - instead an error code will be returned. Call <b>g2c_strerror()</b> to get the error message for any error code.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No Error.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert, Ed Hartnett</p>
<p><b>Date</b></p>
<p>Aug 8, 2022</p>
<p>Definition at line <b>40</b> of file <b>pngunpack.c</b>.</p>
<p>References <b>dec_png()</b>, <b>G2C_ENOMEM</b>, <b>gbits()</b>, <b>int_power()</b>, <b>LOG</b>, and <b>rdieee()</b>.</p>
<p>Referenced by <b>g2c_pngunpackd()</b>, <b>g2c_pngunpackf()</b>, and <b>pngunpack()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
