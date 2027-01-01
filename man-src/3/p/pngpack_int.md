---
title: "pngpack_int(3)"
name: "pngpack_int"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pngpack_int/"
description: "pngpack.c – Pack data with PNG compression."
---

<p>pngpack.c – Pack data with PNG compression.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;math.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>int g2c_pngpackd (double *fld, size_t width, size_t height, int *idrstmpl, unsigned char *cpack, int *lcpack) This subroutine packs up a double data field into PNG image format. int g2c_pngpackf (float *fld, size_t width, size_t height, int *idrstmpl, unsigned char *cpack, int *lcpack) This subroutine packs up a float data field into PNG image format. void pngpack (float *fld, g2int width, g2int height, g2int *idrstmpl, unsigned char *cpack, g2int *lcpack) This subroutine packs up a float data field into PNG image format. static int pngpack_int (void *fld, int fld_is_double, g2int width, g2int height, g2int *idrstmpl, unsigned char *cpack, g2int *lcpack, int verbose) Packs float or double data into PNG image format.</p><h2>Detailed Description</h2>
<p>Pack data with PNG compression.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2003-08-27</p>
<p>Definition in file <b>pngpack.c</b>.</p> <h2>Function Documentation</h2> <h3>int g2c_pngpackd (double * fld, size_t width, size_t height, int * idrstmpl, unsigned char * cpack, int * lcpack)</h3>
<p>This subroutine packs up a double data field into PNG image format. After the data field is scaled, and the reference value is subtracted out, it is treated as a grayscale image and passed to a PNG encoder. It also fills in GRIB2 Data Representation Template 5.41 or 5.40010 with the appropriate values.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Pointer to array of double that contains the data values to pack.
<br/>
<i>width</i> Number of points in the x direction.
<br/>
<i>height</i> Number of points in the y direction.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template 5.41 or 5.40010.</p><ul> <li>0 Reference value - ignored on input, set by pngpack routine.</li> <li>1 Binary Scale Factor - used on input.</li> <li>2 Decimal Scale Factor - used on input.</li> <li>3 number of bits for each grayscale pixel value - ignored on input.</li> <li>4 Original field type - currently ignored on input, set = 0 on output. Data values assumed to be reals.</li>
</ul>
<p><i>cpack</i> The packed data field. <br/> <i>lcpack</i> length of packed field cpack.</p> <p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EPNG</b> Error encoding/decoding PNG data.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Aug 8, 2022</p>
<p>Definition at line <b>348</b> of file <b>pngpack.c</b>.</p>
<p>References <b>G2C_PNG_DRS_TEMPLATE_LEN</b>, and <b>pngpack_int()</b>.</p> <h3>int g2c_pngpackf (float * fld, size_t width, size_t height, int * idrstmpl, unsigned char * cpack, int * lcpack)</h3>
<p>This subroutine packs up a float data field into PNG image format. After the data field is scaled, and the reference value is subtracted out, it is treated as a grayscale image and passed to a PNG encoder. It also fills in GRIB2 Data Representation Template 5.41 or 5.40010 with the appropriate values.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Pointer to array of float that contains the data values to pack.
<br/>
<i>width</i> Number of points in the x direction.
<br/>
<i>height</i> Number of points in the y direction.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template 5.41 or 5.40010.</p><ul> <li>0 Reference value - ignored on input, set by pngpack routine.</li> <li>1 Binary Scale Factor - used on input.</li> <li>2 Decimal Scale Factor - used on input.</li> <li>3 number of bits for each grayscale pixel value - ignored on input.</li> <li>4 Original field type - currently ignored on input, set = 0 on output. Data values assumed to be reals.</li>
</ul>
<p><i>cpack</i> The packed data field. <br/> <i>lcpack</i> length of packed field cpack.</p> <p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EPNG</b> Error encoding/decoding PNG data.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p>Definition at line <b>294</b> of file <b>pngpack.c</b>.</p>
<p>References <b>G2C_PNG_DRS_TEMPLATE_LEN</b>, and <b>pngpack_int()</b>.</p> <h3>void pngpack (float * fld, <b>g2int</b> width, <b>g2int</b> height, <b>g2int</b> * idrstmpl, unsigned char * cpack, <b>g2int</b> * lcpack)</h3>
<p>This subroutine packs up a float data field into PNG image format. After the data field is scaled, and the reference value is subtracted out, it is treated as a grayscale image and passed to a PNG encoder. It also fills in GRIB2 Data Representation Template 5.41 or 5.40010 with the appropriate values.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Pointer to array of float that contains the data values to pack.
<br/>
<i>width</i> Number of points in the x direction.
<br/>
<i>height</i> Number of points in the y direction.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template 5.41 or 5.40010.</p><ul> <li>0 Reference value - ignored on input, set by pngpack routine.</li> <li>1 Binary Scale Factor - used on input.</li> <li>2 Decimal Scale Factor - used on input.</li> <li>3 number of bits for each grayscale pixel value - ignored on input.</li> <li>4 Original field type - currently ignored on input, set = 0 on output. Data values assumed to be reals.</li>
</ul>
<p><i>cpack</i> The packed data field. <br/> <i>lcpack</i> length of packed field cpack.</p> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2003-08-27</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p>Definition at line <b>254</b> of file <b>pngpack.c</b>.</p>
<p>References <b>pngpack_int()</b>.</p>
<p>Referenced by <b>g2_addfield()</b>.</p> <h3>int pngpack_int (void * fld, int fld_is_double, <b>g2int</b> width, <b>g2int</b> height, <b>g2int</b> * idrstmpl, unsigned char * cpack, <b>g2int</b> * lcpack, int verbose) [static]</h3>
<p>Packs float or double data into PNG image format. This is called by <b>pngpack()</b> and pngpackd().</p>

<p>After the data field is scaled, and the reference value is subtracted out, it is treated as a grayscale image and passed to a PNG encoder. It also fills in GRIB2 Data Representation Template 5.41 or 5.40010 with the appropriate values.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Pointer to array of float or double that contains the data values to pack.
<br/>
<i>fld_is_double</i> If non-zero, then fld is double, otherwise float.
<br/>
<i>width</i> Number of points in the x direction. This is passed to the PNG layer as a uint32.
<br/>
<i>height</i> Number of points in the y direction. This is passed to the PNG layer as a uint32.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template 5.41 or 5.40010.</p><ul> <li>0 Reference value - ignored on input, set by pngpack routine.</li> <li>1 Binary Scale Factor - used on input.</li> <li>2 Decimal Scale Factor - used on input.</li> <li>3 number of bits for each grayscale pixel value - ignored on input.</li> <li>4 Original field type - currently ignored on input, set = 0 on output. Data values assumed to be reals.</li>
</ul>
<p><i>cpack</i> The packed data field. <br/> <i>lcpack</i> length of packed field cpack. <br/> <i>verbose</i> If non-zero, error messages will be printed in case of error. Otherwise, error codes will be return but no error messages printed. Calls to the original g2c API may cause error messages to be printed in case of error. For the new g2c_ API, no error messages will be printed - instead an error code will be returned. Call <b>g2c_strerror()</b> to get the error message for any error code.</p> <p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EPNG</b> Error encoding/decoding PNG data.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Aug 8, 2022</p>
<p>Definition at line <b>53</b> of file <b>pngpack.c</b>.</p>
<p>References <b>ALOG2</b>, <b>enc_png()</b>, <b>G2C_EPNG</b>, <b>G2C_NOERROR</b>, <b>int_power()</b>, <b>LOG</b>, <b>mkieee()</b>, and <b>sbits()</b>.</p>
<p>Referenced by <b>g2c_pngpackd()</b>, <b>g2c_pngpackf()</b>, and <b>pngpack()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
