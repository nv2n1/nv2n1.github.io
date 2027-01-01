---
title: "g2_create.c(3)"
name: "g2_create-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2_create-c/"
description: "g2_create.c – Initialize a new GRIB2 message and pack GRIB2 sections 0 (Indicator Section) and 1 (Identification Section)."
---

<p>g2_create.c – Initialize a new GRIB2 message and pack GRIB2 sections 0 (Indicator Section) and 1 (Identification Section).</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdio.h&gt;</code></pre><h3>Macros</h3><pre><code>#define LENSEC0 16
Length of GRIB Section 0. #define MAPSEC1LEN 13
Length of Map Section 1.</code></pre><h3>Functions</h3><p>g2int g2_create (unsigned char *cgrib, g2int *listsec0, g2int *listsec1) Initialize a new GRIB2 message and pack GRIB2 Section 0 (Indicator Section) and Section 1 (Identification Section).</p><h2>Detailed Description</h2>
<p>Initialize a new GRIB2 message and pack GRIB2 sections 0 (Indicator Section) and 1 (Identification Section).</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition in file <b>g2_create.c</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define LENSEC0 16</h3>
<p>Length of GRIB Section 0.</p>
<p>Definition at line <b>11</b> of file <b>g2_create.c</b>.</p>
<p>Referenced by <b>g2_create()</b>.</p> <h3>#define MAPSEC1LEN 13</h3>
<p>Length of Map Section 1.</p>
<p>Definition at line <b>10</b> of file <b>g2_create.c</b>.</p>
<p>Referenced by <b>g2_create()</b>.</p> <h2>Function Documentation</h2> <h3><b>g2int</b> g2_create (unsigned char * cgrib, <b>g2int</b> * listsec0, <b>g2int</b> * listsec1)</h3>
<p>Initialize a new GRIB2 message and pack GRIB2 Section 0 (Indicator Section) and Section 1 (Identification Section). This routine is used with routines <b>g2_addlocal()</b>, <b>g2_addgrid()</b>, <b>g2_addfield()</b>, and <b>g2_gribend()</b> to create a complete GRIB2 message. <b>g2_create()</b> must be called first to initialize a new GRIB2 message. A call to <b>g2_gribend()</b> is required to complete GRIB2 message after all fields have been added.</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> Character array to contain the GRIB2 message. Must be allocated large enough to store the entire GRIB2 message.
<br/>
<i>listsec0</i> Contains information needed for GRIB Indicator Section 0. Must be dimensioned &gt;= 2.</p><ul> <li>listsec0[0] Discipline-GRIB Master Table Number ([Code Table 0.0] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table0-0.shtml)).</li> <li>listsec0[1] GRIB Edition Number (currently 2).</li>
</ul>
<p><i>listsec1</i> Contains information needed for GRIB Identification Section 1. Must be dimensioned &gt;= 13.</p>
<ul> <li>listsec1[0] Id of orginating centre ([Table 0] (https://www.nco.ncep.noaa.gov/pmb/docs/on388/table0.html)).</li> <li>listsec1[1] Id of orginating sub-centre ([Table C] (https://www.nco.ncep.noaa.gov/pmb/docs/on388/tablec.html)).</li> <li>listsec1[2] GRIB Master Tables Version Number ([Table 1.0] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table1-0.shtml)).</li> <li>listsec1[3] GRIB Local Tables Version Number ([Table 1.1] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table1-1.shtml)).</li> <li>listsec1[4] Significance of Reference Time ([Table 1.2] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table1-2.shtml))</li> <li>listsec1[5] Reference Time - Year (4 digits)</li> <li>listsec1[6] Reference Time - Month</li> <li>listsec1[7] Reference Time - Day</li> <li>listsec1[8] Reference Time - Hour</li> <li>listsec1[9] Reference Time - Minute</li> <li>listsec1[10] Reference Time - Second</li> <li>listsec1[11] Production status of data ([Table 1.3] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table1-3.shtml)).</li> <li>listsec1[12] Type of processed data ([Table 1.4] (https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_table1-4.shtml)).</li>
</ul> <p><b>Returns</b></p> <ul> <li>&gt; 0 Current size of new GRIB2 message</li> <li><b>G2_CREATE_GRIB_VERSION</b> Tried to use for version other than GRIB Edition 2</li>
</ul> <p>This routine is intended for use with routines <b>g2_addlocal()</b>, <b>g2_addgrid()</b>, <b>g2_addfield()</b>, and <b>g2_gribend()</b> to create a complete GRIB2 message.</p>

<p><b>Author</b></p>
<p>Stephen Gilbeert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition at line <b>68</b> of file <b>g2_create.c</b>.</p>
<p>References <b>G2_CREATE_GRIB_VERSION</b>, <b>LENSEC0</b>, <b>MAPSEC1LEN</b>, and <b>sbit()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
