---
title: "g2_addlocal.c(3)"
name: "g2_addlocal-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2_addlocal-c/"
description: "g2_addlocal.c – Add a Local Use Section (Section 2) to a GRIB2 message."
---

<p>g2_addlocal.c – Add a Local Use Section (Section 2) to a GRIB2 message.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdio.h&gt;</code></pre><h3>Functions</h3><p>g2int g2_addlocal (unsigned char *cgrib, unsigned char *csec2, g2int lcsec2) Adds a Local Use Section (Section 2) to a GRIB2 message.</p><h2>Detailed Description</h2>
<p>Add a Local Use Section (Section 2) to a GRIB2 message.</p>

<p><b>Author</b></p>
<p>Stephen Gilbeert</p>
<p><b>Date</b></p>
<p>2002-11-01</p>
<p>Definition in file <b>g2_addlocal.c</b>.</p> <h2>Function Documentation</h2> <h3><b>g2int</b> g2_addlocal (unsigned char * cgrib, unsigned char * csec2, <b>g2int</b> lcsec2)</h3>
<p>Adds a Local Use Section (Section 2) to a GRIB2 message. This function is used with routines <b>g2_create()</b>, <b>g2_addgrid()</b>, <b>g2_addfield()</b>, and <b>g2_gribend()</b> to create a complete GRIB2 message.</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> Char array that contains the GRIB2 message to which section 2 should be added. Must be allocated large enough to store the entire GRIB2 message.
<br/>
<i>csec2</i> Character array containing information to be added in Section 2.
<br/>
<i>lcsec2</i> Number of bytes of character array csec2 to be added to Section 2.</p>
<p><b>Returns</b></p>
<p>&gt; 0 = Current size of updated GRIB2 message.</p>
<ul> <li><b>G2_ADD_MSG_INIT</b> GRIB message was not initialized. Need to call routine gribcreate first.</li> <li><b>G2_ADD_MSG_COMPLETE</b> GRIB message already complete. Cannot add new section.</li> <li><b>G2_BAD_SEC_COUNTS</b> Sum of Section byte counts doesn't add to total byte count.</li> <li><b>G2_BAD_SEC</b> Previous Section was not 1 or 7.</li>
</ul>
<p><b>Note</b></p>
<p>The Local Use Section (Section 2) can only follow Section 1 or Section 7 in a GRIB2 message.</p>
<p><b>Author</b></p>
<p>Stephen Gilbeert</p>
<p><b>Date</b></p>
<p>2002-11-01</p>
<p>Definition at line <b>41</b> of file <b>g2_addlocal.c</b>.</p>
<p>References <b>G2_ADD_MSG_COMPLETE</b>, <b>G2_ADD_MSG_INIT</b>, <b>G2_BAD_SEC</b>, <b>G2_BAD_SEC_COUNTS</b>, <b>g2c_check_msg()</b>, <b>G2C_EMSGCOMPLETE</b>, <b>G2C_ENOTGRIB</b>, <b>gbit()</b>, and <b>sbit()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
