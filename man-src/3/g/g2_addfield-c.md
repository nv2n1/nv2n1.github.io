---
title: "g2_addfield.c(3)"
name: "g2_addfield-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2_addfield-c/"
description: "g2_addfield.c – Pack sections 4 through 7 and add them to a GRIB2 message."
---

<p>g2_addfield.c – Pack sections 4 through 7 and add them to a GRIB2 message.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>g2int g2_addfield (unsigned char *cgrib, g2int ipdsnum, g2int *ipdstmpl, float *coordlist, g2int numcoord, g2int idrsnum, g2int *idrstmpl, float *fld, g2int ngrdpts, g2int ibmap, g2int *bmap) Pack sections 4 through 7 and adds them to a GRIB2 message.</p><h2>Detailed Description</h2>
<p>Pack sections 4 through 7 and add them to a GRIB2 message.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-11-05</p>
<p>Definition in file <b>g2_addfield.c</b>.</p> <h2>Function Documentation</h2> <h3><b>g2int</b> g2_addfield (unsigned char * cgrib, <b>g2int</b> ipdsnum, <b>g2int</b> * ipdstmpl, float * coordlist, <b>g2int</b> numcoord, <b>g2int</b> idrsnum, <b>g2int</b> * idrstmpl, float * fld, <b>g2int</b> ngrdpts, <b>g2int</b> ibmap, <b>g2int</b> * bmap)</h3>
<p>Pack sections 4 through 7 and adds them to a GRIB2 message. They are:</p>
<dl> 
<dt>4.</dt> 
<dd>Product Definition Section</dd> 
<dt>5.</dt> 
<dd>Data Representation Section</dd> 
<dt>6.</dt> 
<dd>Bit-Map Section</dd> 
<dt>7.</dt> 
<dd>Data Section</dd>
</dl>
<p>This routine is used with routines <b>g2_create()</b>, <b>g2_addlocal()</b>, <b>g2_addgrid()</b>, and <b>g2_gribend()</b> to create a complete GRIB2 message. Function <b>g2_create()</b> must be called first to initialize a new GRIB2 message. Function <b>g2_addgrid()</b> must be called after <b>g2_create()</b> and before this routine to add the appropriate grid description to the GRIB2 message. A call to <b>g2_gribend()</b> is required to complete GRIB2 message after all fields have been added.</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2002-11-05 Gilbert Initial 2002-12-23 Gilbert Added complex spherical harmonic packing 2003-08-27 Gilbert Added support for new templates using PNG and JPEG2000 algorithms/templates. 2004-11-29 Gilbert JPEG2000 now can use WMO Template 5.40 PNG can use WMO Template 5.41. Added packing algorithm check. 2005-05-10 Gilbert Imposed minimum size on cpack. 2009-01-14 Vuong Changed structure name template to gtemplate 2023-09-08 Engle Added support for new template, 5.42, using CCSDS compression (libaec).</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> Char array that contains the GRIB2 message to which sections 4 through 7 should be added. Must be allocated large enough to store the entire GRIB2 message.
<br/>
<i>ipdsnum</i> Product Definition Template Number (see Code Table 4.0).
<br/>
<i>ipdstmpl</i> Contains the data values for the Product Definition Template specified by ipdsnum.
<br/>
<i>coordlist</i> Array containg floating point values intended to document the vertical discretisation associated to model data on hybrid coordinate vertical levels.
<br/>
<i>numcoord</i> number of values in array coordlist.
<br/>
<i>idrsnum</i> Data Representation Template Number (see Code Table 5.0).
<br/>
<i>idrstmpl</i> The data values for the Data Representation Template specified by idrsnum. Note that some values in this template (eg. reference values, number of bits, etc...) may be changed by the data packing algorithms. Use this to specify scaling factors and order of spatial differencing, if desired.
<br/>
<i>fld</i> Array of data points to pack.
<br/>
<i>ngrdpts</i> Number of data points in grid. i.e. size of fld and bmap.
<br/>
<i>ibmap</i> Bitmap indicator (see Code Table 6.0)</p><ul> <li>0 = bitmap applies and is included in Section 6.</li> <li>1-253 = Predefined bitmap applies.</li> <li>254 = Previously defined bitmap applies to this field.</li> <li>255 = Bit map does not apply to this product.</li>
</ul>
<p><i>bmap</i> Integer array containing bitmap to be added (if ibmap = 0).</p> <p><b>Returns</b></p> <ul> <li>&gt; 0 Current size of updated GRIB2 message</li> <li><b>G2_ADD_MSG_INIT</b> GRIB message was not initialized. Need to call routine <b>g2_create()</b> first.</li> <li><b>G2_ADD_MSG_COMPLETE</b> GRIB message already complete. Cannot add new section.</li> <li><b>G2_BAD_SEC_COUNTS</b> Sum of Section byte counts doesn't add to total byte count.</li> <li><b>G2_BAD_SEC</b> Previous Section was not 3 or 7.</li> <li><b>G2_ADDFIELD_BAD_PDT</b> Could not find requested Product Definition Template.</li> <li><b>G2_ADDFIELD_BAD_GDS</b> Section 3 (GDS) not previously defined in message.</li> <li><b>G2_ADDFIELD_BAD_DRT</b> Tried to use unsupported Data Representationi Template.</li> <li><b>G2_ADDFIELD_BAD_BITMAP</b> Specified use of a previously defined bitmap, but one does not exist in the GRIB message.</li> <li><b>G2_ADDFIELD_BAD_GDT</b> GDT of one of 5.50 through 5.53 required to pack field using DRT 5.51.</li> <li><b>G2_ADDFIELD_ERR</b> Error packing data field.</li>
</ul> <p><b>Note</b></p>
<p>Note that the Sections 4 through 7 can only follow Section 3 or Section 7 in a GRIB2 message.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-11-05</p>
<p>Definition at line <b>100</b> of file <b>g2_addfield.c</b>.</p>
<p>References <b>aecpack()</b>, <b>cmplxpack()</b>, <b>gtemplate::ext</b>, <b>gtemplate::extlen</b>, <b>extpdstemplate()</b>, <b>G2_ADD_MSG_COMPLETE</b>, <b>G2_ADD_MSG_INIT</b>, <b>G2_ADDFIELD_BAD_BITMAP</b>, <b>G2_ADDFIELD_BAD_DRT</b>, <b>G2_ADDFIELD_BAD_GDS</b>, <b>G2_ADDFIELD_BAD_GDT</b>, <b>G2_ADDFIELD_BAD_PDT</b>, <b>G2_ADDFIELD_ERR</b>, <b>G2_BAD_SEC</b>, <b>G2_BAD_SEC_COUNTS</b>, <b>g2c_check_msg()</b>, <b>G2C_EMSGCOMPLETE</b>, <b>G2C_ENOTGRIB</b>, <b>gbit()</b>, <b>getdim()</b>, <b>getdrstemplate()</b>, <b>getpdstemplate()</b>, <b>getpoly()</b>, <b>jpcpack()</b>, <b>gtemplate::map</b>, <b>gtemplate::maplen</b>, <b>mkieee()</b>, <b>gtemplate::needext</b>, <b>pngpack()</b>, <b>sbit()</b>, <b>sbits()</b>, <b>simpack()</b>, and <b>specpack()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
