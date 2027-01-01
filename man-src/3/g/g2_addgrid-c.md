---
title: "g2_addgrid.c(3)"
name: "g2_addgrid-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2_addgrid-c/"
description: "g2_addgrid.c – Pack a Grid Definition Section (Section 3) and adds it to a GRIB2 message."
---

<p>g2_addgrid.c – Pack a Grid Definition Section (Section 3) and adds it to a GRIB2 message.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>g2int g2_addgrid (unsigned char *cgrib, g2int *igds, g2int *igdstmpl, g2int *ideflist, g2int idefnum) Packs a Grid Definition Section (Section 3) and adds it to a GRIB2 message.</p><h2>Detailed Description</h2>
<p>Pack a Grid Definition Section (Section 3) and adds it to a GRIB2 message.</p>

<p><b>Author</b></p>
<p>Stephen Gilbeert</p>
<p><b>Date</b></p>
<p>2002-11-01</p>
<p>Definition in file <b>g2_addgrid.c</b>.</p> <h2>Function Documentation</h2> <h3><b>g2int</b> g2_addgrid (unsigned char * cgrib, <b>g2int</b> * igds, <b>g2int</b> * igdstmpl, <b>g2int</b> * ideflist, <b>g2int</b> idefnum)</h3>
<p>Packs a Grid Definition Section (Section 3) and adds it to a GRIB2 message. This function is used with routines <b>g2_create()</b>, <b>g2_addlocal()</b>, <b>g2_addfield()</b>, and <b>g2_gribend()</b> to create a complete GRIB2 message. <b>g2_create()</b> must be called first to initialize a new GRIB2 message.</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> Char array that contains the GRIB2 message to which section should be added. Must be allocated large enough to store the entire GRIB2 message.
<br/>
<i>igds</i> Contains information needed for GRIB Grid Definition Section 3. Must be dimensioned &gt;= 5.</p><ul> <li>igds[0] Source of grid definition (see Code Table 3.0).</li> <li>igds[1] Number of grid points in the defined grid.</li> <li>igds[2] Number of octets needed for each additional grid points definition. Used to define number of points in each row (or column) for non-regular grids. = 0, if using regular grid.</li> <li>igds[3] Interpretation of list for optional points definition. (See Code Table 3.11).</li> <li>igds[4] Grid Definition Template Number (See Code Table 3.1).</li>
</ul>
<p><i>igdstmpl</i> Contains the data values for the specified Grid Definition Template (igds[4]). Each element of this integer array contains an entry (in the order specified) of Grid Defintion Template. <br/> <i>ideflist</i> (Used if igds[2] != 0) This array contains the number of grid points contained in each row (or column). <br/> <i>idefnum</i> (Used if igds[2] != 0) The number of entries in array ideflist. i.e. number of rows (or columns) for which optional grid points are defined.</p> <p><b>Returns</b></p> <ul> <li>&gt; 0 Current size of updated GRIB2 message</li> <li><b>G2_ADD_MSG_INIT</b> GRIB message was not initialized. Need to call routine gribcreate first.</li> <li><b>G2_ADD_MSG_COMPLETE</b> GRIB message already complete. Cannot add new section.</li> <li><b>G2_BAD_SEC_COUNTS</b> Sum of Section byte counts doesn't add to total byte count</li> <li><b>G2_BAD_SEC</b> Previous Section was not 1, 2 or 7.</li> <li><b>G2_ADDGRID_BAD_GDT</b> Could not find requested Grid Definition Template.</li>
</ul> <p><b>Note</b></p>
<p>The Grid Def Section (Section 3) can only follow Section 1, 2 or Section 7 in a GRIB2 message.</p>
<p><b>Author</b></p>
<p>Stephen Gilbeert</p>
<p><b>Date</b></p>
<p>2002-11-01</p>
<p>Definition at line <b>66</b> of file <b>g2_addgrid.c</b>.</p>
<p>References <b>gtemplate::ext</b>, <b>extgridtemplate()</b>, <b>gtemplate::extlen</b>, <b>G2_ADD_MSG_COMPLETE</b>, <b>G2_ADD_MSG_INIT</b>, <b>G2_ADDGRID_BAD_GDT</b>, <b>G2_BAD_SEC</b>, <b>G2_BAD_SEC_COUNTS</b>, <b>g2c_check_msg()</b>, <b>G2C_EMSGCOMPLETE</b>, <b>G2C_ENOTGRIB</b>, <b>gbit()</b>, <b>getgridtemplate()</b>, <b>gtemplate::map</b>, <b>gtemplate::maplen</b>, <b>gtemplate::needext</b>, <b>sbit()</b>, and <b>sbits()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
