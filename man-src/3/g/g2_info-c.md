---
title: "g2_info.c(3)"
name: "g2_info-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2_info-c/"
description: "g2_info.c – Search through a GRIB2 message and returns the number of gridded fields found in the message and the number (and maximum size) of Local Use Sections."
---

<p>g2_info.c – Search through a GRIB2 message and returns the number of gridded fields found in the message and the number (and maximum size) of Local Use Sections.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>g2int g2_info (unsigned char *cgrib, g2int *listsec0, g2int *listsec1, g2int *numfields, g2int *numlocal) Search through a GRIB2 message and return the number of gridded fields found in the message and the number (and maximum size) of Local Use Sections.</p><h2>Detailed Description</h2>
<p>Search through a GRIB2 message and returns the number of gridded fields found in the message and the number (and maximum size) of Local Use Sections.</p>

<p><b>Author</b></p>
<p>Stephen Gilbeert</p>
<p><b>Date</b></p>
<p>2002-10-28</p>
<p>Definition in file <b>g2_info.c</b>.</p> <h2>Function Documentation</h2> <h3><b>g2int</b> g2_info (unsigned char * cgrib, <b>g2int</b> * listsec0, <b>g2int</b> * listsec1, <b>g2int</b> * numfields, <b>g2int</b> * numlocal)</h3>
<p>Search through a GRIB2 message and return the number of gridded fields found in the message and the number (and maximum size) of Local Use Sections. Other checks are performed to see if the message is a valid GRIB2 message.</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> Pointer to a buffer containing the GRIB2 message.
<br/>
<i>listsec0</i> Pointer to an array that gets the information decoded from GRIB Indicator Section 0. Must be allocated with &gt;= 3 elements (see <b>G2C_SECTION0_LEN</b>).</p><ul> <li>listsec0(0) Discipline-GRIB Master Table Number ([Code Table 0.0] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table0-0.shtml)).</li> <li>listsec0[1] GRIB Edition Number (currently 2).</li> <li>listsec0[2] Length of GRIB message.</li>
</ul>
<p><i>listsec1</i> Pointer to an array that gets the information read from GRIB Identification Section 1. Must be allocated with &gt;= 13 elements (see <b>G2C_SECTION1_LEN</b>).</p>
<ul> <li>listsec1[0] Id of orginating centre ([Table 0] (https://www.nco.ncep.noaa.gov/pmb/docs/on388/table0.html)).</li> <li>listsec1[1] Id of orginating sub-centre ([Table C] (https://www.nco.ncep.noaa.gov/pmb/docs/on388/tablec.html)).</li> <li>listsec1[2] GRIB Master Tables Version Number ([Table 1.0] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table1-0.shtml)).</li> <li>listsec1[3] GRIB Local Tables Version Number ([Table 1.1] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table1-1.shtml)).</li> <li>listsec1[4] Significance of Reference Time ([Table 1.2] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table1-1.shtml))</li> <li>listsec1[5] Reference Time - Year (4 digits)</li> <li>listsec1[6] Reference Time - Month</li> <li>listsec1[7] Reference Time - Day</li> <li>listsec1[8] Reference Time - Hour</li> <li>listsec1[9] Reference Time - Minute</li> <li>listsec1[10] Reference Time - Second</li> <li>listsec1[11] Production status of data ([Table 1.3] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table1-3.shtml)).</li> <li>listsec1[12] Type of processed data ([Table 1.4] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table1-4.shtml)).</li>
</ul>
<p><i>numfields</i> A pointer that gets the number of gridded fields found in the GRIB message. That is, the number of occurences of Sections 4 - 7. <br/> <i>numlocal</i> A pointer that gets the number of Local Use Sections (section 2) found in the GRIB message.</p> <p><b>Returns</b></p>
<p>0 for success, otherwise:</p><ul> <li><b>G2_INFO_NO_GRIB</b> Beginning characters &quot;GRIB&quot; not found.</li> <li><b>G2_INFO_GRIB_VERSION</b> GRIB message is not Edition 2.</li> <li><b>G2_INFO_NO_SEC1</b> Could not find Section 1, where expected.</li> <li><b>G2_INFO_WRONG_END</b> End string &quot;7777&quot; found, but not where expected.</li> <li><b>G2_INFO_BAD_END</b> End string &quot;7777&quot; not found at end of message.</li> <li><b>G2_INFO_INVAL_SEC</b> Invalid section number found.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbeert</p>
<p><b>Date</b></p>
<p>2002-10-28</p>
<p>Definition at line <b>70</b> of file <b>g2_info.c</b>.</p>
<p>References <b>G2_INFO_BAD_END</b>, <b>G2_INFO_GRIB_VERSION</b>, <b>G2_INFO_INVAL_SEC</b>, <b>G2_INFO_NO_GRIB</b>, <b>G2_INFO_NO_SEC1</b>, <b>G2_INFO_WRONG_END</b>, <b>gbit()</b>, and <b>LOG</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
