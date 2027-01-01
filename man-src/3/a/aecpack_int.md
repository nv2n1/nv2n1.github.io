---
title: "aecpack_int(3)"
name: "aecpack_int"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aecpack_int/"
description: "aecpack.c – Pack array of float/double using AEC/CCSDS compression."
---

<p>aecpack.c – Pack array of float/double using AEC/CCSDS compression.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;libaec.h&gt;
#include &lt;math.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>void aecpack (float *fld, g2int width, g2int height, g2int *idrstmpl, unsigned char *cpack, g2int *lcpack) This function packs up a float array into a AEC code stream. static int aecpack_int (void *fld, int fld_is_double, g2int width, g2int height, g2int *idrstmpl, unsigned char *cpack, g2int *lcpack, int verbose) Pack a float or double array into a AEC/CCSDS code stream. int g2c_aecpackd (double *fld, size_t width, size_t height, int *idrstmpl, unsigned char *cpack, size_t *lcpack) This function packs up a double array into a AEC code stream. int g2c_aecpackf (float *fld, size_t width, size_t height, int *idrstmpl, unsigned char *cpack, size_t *lcpack) This function packs up a float array into a AEC code stream.</p><h2>Detailed Description</h2>
<p>Pack array of float/double using AEC/CCSDS compression.</p>

<p><b>Author</b></p>
<p>Eric Engle</p>
<p><b>Date</b></p>
<p>2023-09-10</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2023-09-10 Engle Initial; Adapted from <b>aecpack.c</b>. 2023-10-16 Engle Added include libaec to set default values for CCSDS parameters.</p>
<p>Definition in file <b>aecpack.c</b>.</p> <h2>Function Documentation</h2> <h3>void aecpack (float * fld, <b>g2int</b> width, <b>g2int</b> height, <b>g2int</b> * idrstmpl, unsigned char * cpack, <b>g2int</b> * lcpack)</h3>
<p>This function packs up a float array into a AEC code stream. After the data are scaled, and the reference value is subtracted out, the data are passed to the AEC encoder.</p>

<p>This function also fills in GRIB2 Data Representation Template 5.42 with the appropriate values.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Pointer to the float data values to pack.
<br/>
<i>width</i> The number of points in the x direction.
<br/>
<i>height</i> The number of points in the y direction.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template Table 5.42.</p><ul> <li>0 Reference value - ignored on input, set by aecpack routine.</li> <li>1 Binary Scale Factor - used on input, unchanged by aecpack routine.</li> <li>2 Decimal Scale Factor - used on input, unchanged by aecpack routine.</li> <li>3 number of bits for each data value - ignored on input</li> <li>4 Original field type - currently ignored on input Data values assumed to be reals. Set to 0 on output.</li> <li>5 CCSDS compression options mask.</li> <li>6 Block size.</li> <li>7 Reference sample interval. May be modified in this function.</li>
</ul>
<p><i>cpack</i> A pointer that will get the packed data field. Must be allocated before this function is called. Pass the allocated size in the lcpack parameter. <br/> <i>lcpack</i> Pointer that gets the length of packed field in cpack. This must be set by the calling function to the size available in cpack.</p> <p><b>Author</b></p>
<p>Eric Engle (adapted from jpcpack)</p>
<p>Definition at line <b>297</b> of file <b>aecpack.c</b>.</p>
<p>References <b>aecpack_int()</b>.</p>
<p>Referenced by <b>g2_addfield()</b>.</p> <h3>int aecpack_int (void * fld, int fld_is_double, <b>g2int</b> width, <b>g2int</b> height, <b>g2int</b> * idrstmpl, unsigned char * cpack, <b>g2int</b> * lcpack, int verbose) [static]</h3>
<p>Pack a float or double array into a AEC/CCSDS code stream.</p>
<p><b>Parameters</b></p>
<p><i>fld</i> Pointer to the float or double data values to pack.
<br/>
<i>fld_is_double</i> If non-zero, then fld points to array of doubles, otherwise an array of floats.
<br/>
<i>width</i> The number of points in the x direction.
<br/>
<i>height</i> The number of points in the y direction.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template Table 5.42. May be modified in this function.
<br/>
<i>cpack</i> A pointer that will get the packed data field. Must be allocated before this function is called. Pass the allocated size in the lcpack parameter.
<br/>
<i>lcpack</i> Pointer that gets the length of packed field in cpack. This must also be set by the calling function to the size available in cpack.
<br/>
<i>verbose</i> If non-zero, error messages will be printed in case of error. Otherwise, error codes will be return but no error messages printed. Calls to the original g2c API may cause error messages to be printed in case of error. For the new g2c_ API, no error messages will be printed - instead an error code will be returned. Call <b>g2c_strerror()</b> to get the error message for any error code.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EAEC</b> Error encoding/decoding AEC data.</li>
</ul> <p><b>Author</b></p>
<p>Eric Engle</p>
<p>Definition at line <b>52</b> of file <b>aecpack.c</b>.</p>
<p>References <b>ALOG2</b>, <b>enc_aec()</b>, <b>G2C_EAEC</b>, <b>G2C_NOERROR</b>, <b>int_power()</b>, <b>LOG</b>, <b>mkieee()</b>, and <b>sbits()</b>.</p>
<p>Referenced by <b>aecpack()</b>, <b>g2c_aecpackd()</b>, and <b>g2c_aecpackf()</b>.</p> <h3>int g2c_aecpackd (double * fld, size_t width, size_t height, int * idrstmpl, unsigned char * cpack, size_t * lcpack)</h3>
<p>This function packs up a double array into a AEC code stream. After the data are scaled, and the reference value is subtracted out, the data are passed to the AEC encoder.</p>

<p>This function also fills in GRIB2 Data Representation Template 5.42 with the appropriate values.</p>

<p>This function is the V2 API version of <b>aecpack()</b> for floats.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Pointer to the float data values to pack.
<br/>
<i>width</i> The number of points in the x direction.
<br/>
<i>height</i> The number of points in the y direction.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template Table 5.42.</p><ul> <li>0 Reference value - ignored on input, set by aecpack routine.</li> <li>1 Binary Scale Factor - used on input, unchanged by aecpack routine.</li> <li>2 Decimal Scale Factor - used on input, unchanged by aecpack routine.</li> <li>3 number of bits for each data value - ignored on input</li> <li>4 Original field type - currently ignored on input Data values assumed to be reals. Set to 0 on output.</li> <li>5 CCSDS compression options mask.</li> <li>6 Block size.</li> <li>7 Reference sample interval. May be modified in this function.</li>
</ul>
<p><i>cpack</i> A pointer that will get the packed data field. Must be allocated before this function is called. Pass the allocated size in the lcpack parameter. <br/> <i>lcpack</i> Pointer that gets the length of packed field in cpack. This must be set by the calling function to the size available in cpack.</p> <p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EAEC</b> Error encoding/decoding AEC data.</li>
</ul> <p><b>Author</b></p>
<p>Eric Engle (adapted from jpcpack)</p>
<p>Definition at line <b>410</b> of file <b>aecpack.c</b>.</p>
<p>References <b>aecpack_int()</b>, and <b>G2C_AEC_DRS_TEMPLATE_LEN</b>.</p> <h3>int g2c_aecpackf (float * fld, size_t width, size_t height, int * idrstmpl, unsigned char * cpack, size_t * lcpack)</h3>
<p>This function packs up a float array into a AEC code stream. After the data are scaled, and the reference value is subtracted out, the data are passed to the AEC encoder.</p>

<p>This function also fills in GRIB2 Data Representation Template 5.42 with the appropriate values.</p>

<p>This function is the V2 API version of <b>aecpack()</b> for floats.</p>

<p><b>Parameters</b></p>
<p><i>fld</i> Pointer to the float data values to pack.
<br/>
<i>width</i> The number of points in the x direction.
<br/>
<i>height</i> The number of points in the y direction.
<br/>
<i>idrstmpl</i> Contains the array of values for Data Representation Template Table 5.42.</p><ul> <li>0 Reference value - ignored on input, set by aecpack routine.</li> <li>1 Binary Scale Factor - used on input, unchanged by aecpack routine.</li> <li>2 Decimal Scale Factor - used on input, unchanged by aecpack routine.</li> <li>3 number of bits for each data value - ignored on input</li> <li>4 Original field type - currently ignored on input Data values assumed to be reals. Set to 0 on output.</li> <li>5 CCSDS compression options mask.</li> <li>6 Block size.</li> <li>7 Reference sample interval. May be modified in this function.</li>
</ul>
<p><i>cpack</i> A pointer that will get the packed data field. Must be allocated before this function is called. Pass the allocated size in the lcpack parameter. <br/> <i>lcpack</i> Pointer that gets the length of packed field in cpack. This must be set by the calling function to the size available in cpack.</p> <p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EAEC</b> Error encoding/decoding AEC data.</li>
</ul> <p><b>Author</b></p>
<p>Eric Engle (adapted from jpcpack)</p>
<p>Definition at line <b>346</b> of file <b>aecpack.c</b>.</p>
<p>References <b>aecpack_int()</b>, and <b>G2C_AEC_DRS_TEMPLATE_LEN</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
