---
title: "jpcpack_int(3)"
name: "jpcpack_int"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jpcpack_int/"
description: "jpcpack.c – Pack and unpack an array of float/double using JPEG2000."
---

<p>jpcpack.c – Pack and unpack an array of float/double using JPEG2000.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;math.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>int g2c_jpcpackd (double *fld, size_t width, size_t height, int *idrstmpl, unsigned char *cpack, size_t *lcpack) This function packs up a double array into a JPEG2000 code stream. int g2c_jpcpackf (float *fld, size_t width, size_t height, int *idrstmpl, unsigned char *cpack, size_t *lcpack) This function packs up a float array into a JPEG2000 code stream. void jpcpack (float *fld, g2int width, g2int height, g2int *idrstmpl, unsigned char *cpack, g2int *lcpack) This function packs up a float array into a JPEG2000 code stream. static int jpcpack_int (void *fld, int fld_is_double, g2int width, g2int height, g2int *idrstmpl, unsigned char *cpack, g2int *lcpack, int verbose) Packs a float or double array into a JPEG2000 code stream.</p><h2>Detailed Description</h2>
<p>Pack and unpack an array of float/double using JPEG2000.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2003-08-17</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2003-08-17 Gilbert Initial. 2004-11-92 Gilbert Fixed bug packing a near constant field. 2004-07-19 Gilbert If jpeg2000 encoding fails, try again with different encoder options. 2005-05-10 Gilbert Imposed minimum size on cpack. 2022-08-12 Hartnett Now handle doubles too.</p>
<p>Definition in file <b>jpcpack.c</b>.</p> <h2>Function Documentation</h2> <h3>int g2c_jpcpackd (double * fld, size_t width, size_t height, int * idrstmpl, unsigned char * cpack, size_t * lcpack)</h3>
<p>This function packs up a double array into a JPEG2000 code stream. After the data are scaled, and the reference value is subtracted out, the data are treated as a grayscale image and passed to a JPEG2000 encoder.</p>

<p>This function also fills in GRIB2 Data Representation Template 5.40 or 5.40000 with the appropriate values.</p>

<p>This function is the V2 API version of <b>jpcpack()</b> for doubles.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Pointer to the double data values to pack.
<br/>
<i>width</i> The number of points in the x direction.
<br/>
<i>height</i> The number of points in the y direction.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template Table 5.40 or 5.40000.</p><ul> <li>0 Reference value - ignored on input, set by jpcpack routine.</li> <li>1 Binary Scale Factor - used on input, unchanged by jpcpack routine.</li> <li>2 Decimal Scale Factor - used on input, unchanged by jpcpack routine.</li> <li>3 number of bits for each data value - ignored on input</li> <li>4 Original field type - currently ignored on input Data values assumed to be reals. Set to 0 on output.</li> <li>5 if 0 use lossless compression, if 1 use lossy compression.</li> <li>6 Desired compression ratio, if idrstmpl[5]=1. Set to 255, if idrstmpl[5]=0. May be modified in this function.</li>
</ul>
<p><i>cpack</i> A pointer that will get the packed data field. Must be allocated before this function is called. Pass the allocated size in the lcpack parameter. <br/> <i>lcpack</i> Pointer that gets the length of packed field in cpack. This must be set by the calling function to the size available in cpack.</p> <p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EJPEG</b> Error encoding/decoding JPEG data.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p>Definition at line <b>386</b> of file <b>jpcpack.c</b>.</p>
<p>References <b>G2C_JPEG_DRS_TEMPLATE_LEN</b>, and <b>jpcpack_int()</b>.</p> <h3>int g2c_jpcpackf (float * fld, size_t width, size_t height, int * idrstmpl, unsigned char * cpack, size_t * lcpack)</h3>
<p>This function packs up a float array into a JPEG2000 code stream. After the data are scaled, and the reference value is subtracted out, the data are treated as a grayscale image and passed to a JPEG2000 encoder.</p>

<p>This function also fills in GRIB2 Data Representation Template 5.40 or 5.40000 with the appropriate values.</p>

<p>This function is the V2 API version of <b>jpcpack()</b> for floats.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Pointer to the float data values to pack.
<br/>
<i>width</i> The number of points in the x direction.
<br/>
<i>height</i> The number of points in the y direction.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template Table 5.40 or 5.40000.</p><ul> <li>0 Reference value - ignored on input, set by jpcpack routine.</li> <li>1 Binary Scale Factor - used on input, unchanged by jpcpack routine.</li> <li>2 Decimal Scale Factor - used on input, unchanged by jpcpack routine.</li> <li>3 number of bits for each data value - ignored on input</li> <li>4 Original field type - currently ignored on input Data values assumed to be reals. Set to 0 on output.</li> <li>5 if 0 use lossless compression, if 1 use lossy compression.</li> <li>6 Desired compression ratio, if idrstmpl[5]=1. Set to 255, if idrstmpl[5]=0. May be modified in this function.</li>
</ul>
<p><i>cpack</i> A pointer that will get the packed data field. Must be allocated before this function is called. Pass the allocated size in the lcpack parameter. <br/> <i>lcpack</i> Pointer that gets the length of packed field in cpack. This must be set by the calling function to the size available in cpack.</p> <p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EJPEG</b> Error encoding/decoding JPEG data.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p>Definition at line <b>320</b> of file <b>jpcpack.c</b>.</p>
<p>References <b>G2C_JPEG_DRS_TEMPLATE_LEN</b>, and <b>jpcpack_int()</b>.</p> <h3>void jpcpack (float * fld, <b>g2int</b> width, <b>g2int</b> height, <b>g2int</b> * idrstmpl, unsigned char * cpack, <b>g2int</b> * lcpack)</h3>
<p>This function packs up a float array into a JPEG2000 code stream. After the data are scaled, and the reference value is subtracted out, the data are treated as a grayscale image and passed to a JPEG2000 encoder.</p>

<p>This function also fills in GRIB2 Data Representation Template 5.40 or 5.40000 with the appropriate values.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Pointer to the float data values to pack.
<br/>
<i>width</i> The number of points in the x direction.
<br/>
<i>height</i> The number of points in the y direction.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template Table 5.40 or 5.40000.</p><ul> <li>0 Reference value - ignored on input, set by jpcpack routine.</li> <li>1 Binary Scale Factor - used on input, unchanged by jpcpack routine.</li> <li>2 Decimal Scale Factor - used on input, unchanged by jpcpack routine.</li> <li>3 number of bits for each data value - ignored on input</li> <li>4 Original field type - currently ignored on input Data values assumed to be reals. Set to 0 on output.</li> <li>5 if 0 use lossless compression, if 1 use lossy compression.</li> <li>6 Desired compression ratio, if idrstmpl[5]=1. Set to 255, if idrstmpl[5]=0. May be modified in this function.</li>
</ul>
<p><i>cpack</i> A pointer that will get the packed data field. Must be allocated before this function is called. Pass the allocated size in the lcpack parameter. <br/> <i>lcpack</i> Pointer that gets the length of packed field in cpack. This must be set by the calling function to the size available in cpack.</p> <p><b>Author</b></p>
<p>Stephen Gilbert, Ed Hartnett</p>
<p>Definition at line <b>269</b> of file <b>jpcpack.c</b>.</p>
<p>References <b>jpcpack_int()</b>.</p>
<p>Referenced by <b>g2_addfield()</b>.</p> <h3>int jpcpack_int (void * fld, int fld_is_double, <b>g2int</b> width, <b>g2int</b> height, <b>g2int</b> * idrstmpl, unsigned char * cpack, <b>g2int</b> * lcpack, int verbose) [static]</h3>
<p>Packs a float or double array into a JPEG2000 code stream. This function is used by <b>jpcpack()</b>, <b>g2c_jpcpackf()</b>, and <b>g2c_jpcpackd()</b>.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Pointer to the float or double data values to pack.
<br/>
<i>fld_is_double</i> If non-zero, then fld points to array of doubles, otherwise an array of floats.
<br/>
<i>width</i> The number of points in the x direction.
<br/>
<i>height</i> The number of points in the y direction.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template Table 5.40 or 5.40000. May be modified in this function.
<br/>
<i>cpack</i> A pointer that will get the packed data field. Must be allocated before this function is called. Pass the allocated size in the lcpack parameter.
<br/>
<i>lcpack</i> Pointer that gets the length of packed field in cpack. This must also be set by the calling function to the size available in cpack.
<br/>
<i>verbose</i> If non-zero, error messages will be printed in case of error. Otherwise, error codes will be return but no error messages printed. Calls to the original g2c API may cause error messages to be printed in case of error. For the new g2c_ API, no error messages will be printed - instead an error code will be returned. Call <b>g2c_strerror()</b> to get the error message for any error code.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EJPEG</b> Error encoding/decoding JPEG data.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert, Ed Hartnett</p>
<p>Definition at line <b>54</b> of file <b>jpcpack.c</b>.</p>
<p>References <b>ALOG2</b>, <b>enc_jpeg2000()</b>, <b>G2C_EJPEG</b>, <b>G2C_NOERROR</b>, <b>int_power()</b>, <b>LOG</b>, <b>mkieee()</b>, and <b>sbits()</b>.</p>
<p>Referenced by <b>g2c_jpcpackd()</b>, <b>g2c_jpcpackf()</b>, and <b>jpcpack()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
