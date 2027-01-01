---
title: "g2c_unpack7_int(3)"
name: "g2c_unpack7_int"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2c_unpack7_int/"
description: "g2_unpack7.c – Unpack Section 7 (Data Section) of a GRIB2 message."
---

<p>g2_unpack7.c – Unpack Section 7 (Data Section) of a GRIB2 message.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;memory.h&gt;
#include &lt;string.h&gt;</code></pre><h3>Functions</h3><p>g2int g2_unpack7 (unsigned char *cgrib, g2int *iofst, g2int igdsnum, g2int *igdstmpl, g2int idrsnum, g2int *idrstmpl, g2int ndpts, float **fld) This subroutine unpacks Section 7 (Data Section) of a GRIB2 message. int g2c_unpack7 (unsigned char *cgrib, int igdsnum, int gds_tmpl_len, long long int *gdstmpl, int idrsnum, int drs_tmpl_len, long long int *drstmpl, int ndpts, float *fld) This subroutine unpacks Section 7 (Data Section) of a GRIB2 message. static g2int g2c_unpack7_int (unsigned char *cgrib, g2int *iofst, g2int igdsnum, g2int *igdstmpl, g2int idrsnum, g2int *idrstmpl, g2int ndpts, int v1, float **fld) Unpacks Section 7 (Data Section) of a GRIB2 message.</p><h2>Detailed Description</h2>
<p>Unpack Section 7 (Data Section) of a GRIB2 message.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2002-10-31 Gilbert Initial 2002-12-20 Gilbert Added GDT info to arguments and added 5.51 processing. 2003-08-29 Gilbert New templates using PNG and JPEG2000 algorithms/templates. 2004-11-29 Gilbert JPEG2000 now allowed to use WMO Template 5.40 PNG allowed to use 5.41 2004-12-16 Taylor Added check on comunpack return code. 2008-12-23 Wesley Initialize Number of data points unpacked. 2022-10-04 Hartnett Added <b>g2c_unpack7()</b>. 2023-10-16 Engle Added support for DRT 5.42, AEC compression.</p>
<p>Definition in file <b>g2_unpack7.c</b>.</p> <h2>Function Documentation</h2> <h3><b>g2int</b> g2_unpack7 (unsigned char * cgrib, <b>g2int</b> * iofst, <b>g2int</b> igdsnum, <b>g2int</b> * igdstmpl, <b>g2int</b> idrsnum, <b>g2int</b> * idrstmpl, <b>g2int</b> ndpts, float ** fld)</h3>
<p>This subroutine unpacks Section 7 (Data Section) of a GRIB2 message. This function is maintained for backward compatibility. Users may wish to use the newer <b>g2c_unpack7()</b> function instead.</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> char array containing Section 7 of the GRIB2 message
<br/>
<i>iofst</i> Pointer to a bit offset of the beginning of Section 7 in cgrib. This is updated by this function to reflect the data read in this function. After this function is successfully called, the value pointed to by iofst will be the number of bits to the end of section 7 in cbuf.
<br/>
<i>igdsnum</i> Grid Definition Template Number (see Code Table 3.0). (Only used for DRS Template 5.51.)
<br/>
<i>igdstmpl</i> Pointer to an integer array containing the data values for the specified Grid Definition Template (N=igdsnum). Each element of this integer array contains an entry (in the order specified) of Grid Definition Template 3.N. (Only used for DRS Template 5.51).
<br/>
<i>idrsnum</i> Data Representation Template Number (see Code Table 5.0).
<br/>
<i>idrstmpl</i> Pointer to an integer array containing the data values for the specified Data Representation Template (N=idrsnum). Each element of this integer array contains an entry (in the order specified) of Data Representation Template 5.N
<br/>
<i>ndpts</i> Number of data points to be unpacked and returned.
<br/>
<i>fld</i> Pointer to a float pointer which gets a pointer to an array allocated by this function to hold the unpacked data. This memory must be freed by the caller.</p>
<p><b>Returns</b></p> <ul> <li><b>G2_NO_ERROR</b> No error.</li> <li><b>G2_UNPACK_BAD_SEC</b> Array passed had incorrect section number.</li> <li><b>G2_UNPACK7_BAD_DRT</b> Unrecognized Data Representation Template.</li> <li><b>G2_UNPACK7_WRONG_GDT</b> need one of GDT 3.50 through 3.53 to decode DRT 5.51</li> <li><b>G2_UNPACK_NO_MEM</b> Memory allocation error.</li> <li><b>G2_UNPACK7_CORRUPT_SEC</b> Corrupt section 7.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition at line <b>214</b> of file <b>g2_unpack7.c</b>.</p>
<p>References <b>g2c_unpack7_int()</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h3>int g2c_unpack7 (unsigned char * cgrib, int igdsnum, int gds_tmpl_len, long long int * gdstmpl, int idrsnum, int drs_tmpl_len, long long int * drstmpl, int ndpts, float * fld)</h3>
<p>This subroutine unpacks Section 7 (Data Section) of a GRIB2 message. This function is the newer version of <b>g2_unpack7()</b>.</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> char array containing Section 7 of the GRIB2 message
<br/>
<i>igdsnum</i> Grid Definition Template Number (see Code Table 3.0). (Only used for DRS Template 5.51.) May be zero for other templates.
<br/>
<i>gds_tmpl_len</i> Number of elements in the GDS template.
<br/>
<i>gdstmpl</i> Pointer to an integer array containing the data values for the specified Grid Definition Template (N=igdsnum). Each element of this integer array contains an entry (in the order specified) of Grid Definition Template 3.N. (Only used for DRS Template 5.51). May be NULL.
<br/>
<i>idrsnum</i> Data Representation Template Number (see Code Table 5.0).
<br/>
<i>drs_tmpl_len</i> Number of elements in the DRS template.
<br/>
<i>drstmpl</i> Pointer to an integer array containing the data values for the specified Data Representation Template (N=idrsnum). Each element of this integer array contains an entry (in the order specified) of Data Representation Template 5.N
<br/>
<i>ndpts</i> Number of data points to be unpacked and returned.
<br/>
<i>fld</i> Pointer which the data. Memory must be allocated in advance by caller.</p>
<p><b>Returns</b></p> <ul> <li><b>G2_NO_ERROR</b> No error.</li> <li><b>G2_UNPACK_BAD_SEC</b> Array passed had incorrect section number.</li> <li><b>G2_UNPACK7_BAD_DRT</b> Unrecognized Data Representation Template.</li> <li><b>G2_UNPACK7_WRONG_GDT</b> need one of GDT 3.50 through 3.53 to decode DRT 5.51</li> <li><b>G2_UNPACK_NO_MEM</b> Memory allocation error.</li> <li><b>G2_UNPACK7_CORRUPT_SEC</b> Corrupt section 7.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition at line <b>259</b> of file <b>g2_unpack7.c</b>.</p>
<p>References <b>G2C_EINVAL</b>, <b>G2C_ENOMEM</b>, <b>g2c_unpack7_int()</b>, and <b>LOG</b>.</p>
<p>Referenced by <b>g2c_get_prod()</b>.</p> <h3><b>g2int</b> g2c_unpack7_int (unsigned char * cgrib, <b>g2int</b> * iofst, <b>g2int</b> igdsnum, <b>g2int</b> * igdstmpl, <b>g2int</b> idrsnum, <b>g2int</b> * idrstmpl, <b>g2int</b> ndpts, int v1, float ** fld) [static]</h3>
<p>Unpacks Section 7 (Data Section) of a GRIB2 message. This function is the internal function called by both <b>g2_unpack7()</b> and <b>g2c_unpack7()</b>.</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> char array containing Section 7 of the GRIB2 message
<br/>
<i>iofst</i> Pointer to a bit offset of the beginning of Section 7 in cgrib. This is updated by this function to reflect the data read in this function. After this function is successfully called, the value pointed to by iofst will be the number of bits to the end of section 7 in cbuf.
<br/>
<i>igdsnum</i> Grid Definition Template Number (see Code Table 3.0). (Only used for DRS Template 5.51. May be 0 for other templates.)
<br/>
<i>igdstmpl</i> Pointer to an integer array containing the data values for the specified Grid Definition Template (N=igdsnum). Each element of this integer array contains an entry (in the order specified) of Grid Definition Template 3.N. (Only used for DRS Template 5.51, may be NULL for other templates).
<br/>
<i>idrsnum</i> Data Representation Template Number (see Code Table 5.0).
<br/>
<i>idrstmpl</i> Pointer to an integer array containing the data values for the specified Data Representation Template (N=idrsnum). Each element of this integer array contains an entry (in the order specified) of Data Representation Template 5.N
<br/>
<i>ndpts</i> Number of data points to be unpacked and returned.
<br/>
<i>v1</i> If non-zero, then act like the V1 G2C API. This includes:</p><ul> <li>printing error messages to stderr in the event of error.</li> <li>returning V1 error codes.</li>
</ul>
<p><i>fld</i> Pointer to a float pointer which gets a pointer to an array allocated by this function to hold the unpacked data. This memory must be freed by the caller.</p> <p><b>Returns</b></p> <ul> <li><b>G2_NO_ERROR</b> No error.</li> <li><b>G2_UNPACK_BAD_SEC</b> Array passed had incorrect section number.</li> <li><b>G2_UNPACK7_BAD_DRT</b> Unrecognized Data Representation Template.</li> <li><b>G2_UNPACK7_WRONG_GDT</b> need one of GDT 3.50 through 3.53 to decode DRT 5.51</li> <li><b>G2_UNPACK_NO_MEM</b> Memory allocation error.</li> <li><b>G2_UNPACK7_CORRUPT_SEC</b> Corrupt section 7.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition at line <b>67</b> of file <b>g2_unpack7.c</b>.</p>
<p>References <b>aecunpack()</b>, <b>comunpack()</b>, <b>G2_NO_ERROR</b>, <b>G2_UNPACK7_BAD_DRT</b>, <b>G2_UNPACK7_CORRUPT_SEC</b>, <b>G2_UNPACK7_WRONG_GDT</b>, <b>G2_UNPACK_BAD_SEC</b>, <b>G2_UNPACK_NO_MEM</b>, <b>gbit()</b>, <b>jpcunpack()</b>, <b>LOG</b>, <b>pngunpack()</b>, <b>rdieee()</b>, <b>simunpack()</b>, and <b>specunpack()</b>.</p>
<p>Referenced by <b>g2_unpack7()</b>, and <b>g2c_unpack7()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
