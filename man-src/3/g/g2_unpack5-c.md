---
title: "g2_unpack5.c(3)"
name: "g2_unpack5-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2_unpack5-c/"
description: "g2_unpack5.c – Unpack Section 5 (Data Representation Section) of a GRIB2 message."
---

<p>g2_unpack5.c – Unpack Section 5 (Data Representation Section) of a GRIB2 message.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>g2int g2_unpack5 (unsigned char *cgrib, g2int *iofst, g2int *ndpts, g2int *idrsnum, g2int **idrstmpl, g2int *mapdrslen) Unpack Section 5 (Data Representation Section) of a GRIB2 message.</p><h2>Detailed Description</h2>
<p>Unpack Section 5 (Data Representation Section) of a GRIB2 message.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition in file <b>g2_unpack5.c</b>.</p> <h2>Function Documentation</h2> <h3><b>g2int</b> g2_unpack5 (unsigned char * cgrib, <b>g2int</b> * iofst, <b>g2int</b> * ndpts, <b>g2int</b> * idrsnum, <b>g2int</b> ** idrstmpl, <b>g2int</b> * mapdrslen)</h3>
<p>Unpack Section 5 (Data Representation Section) of a GRIB2 message.</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2002-10-31 Gilbert Initial 2009-01-14 Vuong Changed structure name template to gtemplate</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> char array containing Section 5 of the GRIB2 message.
<br/>
<i>iofst</i> Bit offset for the beginning of Section 5 in cgrib. Returned with bit offset at the end of Section 5.
<br/>
<i>ndpts</i> Number of data points unpacked and returned.
<br/>
<i>idrsnum</i> Data Representation Template Number (see Code Table 5.0).
<br/>
<i>idrstmpl</i> Pointer to an integer array containing the data values for the specified Data Representation Template (N=idrsnum). Each element of this integer array contains an entry (in the order specified) of Data Representation Template 5.N.
<br/>
<i>mapdrslen-</i> Number of elements in idrstmpl. i.e. number of entries in Data Representation Template 5.N (N=idrsnum).</p>
<p><b>Returns</b></p> <ul> <li><b>G2_NO_ERROR</b> No error.</li> <li><b>G2_UNPACK_BAD_SEC</b> Array passed had incorrect section number.</li> <li><b>G2_UNPACK_NO_MEM</b> Memory allocation error.</li> <li><b>G2_UNPACK5_BAD_DRT</b> &quot;GRIB&quot; message contains an undefined Data Representation Template.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition at line <b>40</b> of file <b>g2_unpack5.c</b>.</p>
<p>References <b>gtemplate::ext</b>, <b>extdrstemplate()</b>, <b>gtemplate::extlen</b>, <b>G2_NO_ERROR</b>, <b>G2_UNPACK5_BAD_DRT</b>, <b>G2_UNPACK_BAD_SEC</b>, <b>G2_UNPACK_NO_MEM</b>, <b>gbit()</b>, <b>getdrstemplate()</b>, <b>gtemplate::map</b>, <b>gtemplate::maplen</b>, and <b>gtemplate::needext</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
