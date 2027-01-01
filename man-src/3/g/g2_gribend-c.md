---
title: "g2_gribend.c(3)"
name: "g2_gribend-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2_gribend-c/"
description: "g2_gribend.c – Finalize a GRIB2 message after all grids and fields have been added."
---

<p>g2_gribend.c – Finalize a GRIB2 message after all grids and fields have been added.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdio.h&gt;</code></pre><h3>Functions</h3><p>g2int g2_gribend (unsigned char *cgrib) Finalize a GRIB2 message after all grids and fields have been added.</p><h2>Detailed Description</h2>
<p>Finalize a GRIB2 message after all grids and fields have been added.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition in file <b>g2_gribend.c</b>.</p> <h2>Function Documentation</h2> <h3><b>g2int</b> g2_gribend (unsigned char * cgrib)</h3>
<p>Finalize a GRIB2 message after all grids and fields have been added. This function adds the End Section (&quot;7777&quot;) to the end of the GRIB message and calculates the length and stores it in the appropriate place in Section 0. This routine is used with routines <b>g2_create()</b>, <b>g2_addlocal()</b>, <b>g2_addgrid()</b>, and <b>g2_addfield()</b> to create a complete GRIB2 message.</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> Char array containing all the data sections added be previous calls to <b>g2_create()</b>, <b>g2_addlocal()</b>, <b>g2_addgrid()</b>, and <b>g2_addfield()</b>. After function is called, contains the finalized GRIB2 message.</p>
<p><b>Returns</b></p> <ul> <li>&gt; 0 Length of the final GRIB2 message in bytes.</li> <li><b>G2_GRIBEND_MSG_INIT</b> GRIB message was not initialized - call <b>g2_create()</b> first.</li> <li><b>G2_BAD_SEC_COUNTS</b> Sum of Section byte counts doesn't add to total byte count.</li> <li><b>G2_BAD_SEC</b> Previous Section was not 7.</li>
</ul> <p><b>Note</b></p>
<p>This routine is intended for use with routines <b>g2_create()</b>, <b>g2_addlocal()</b>, <b>g2_addgrid()</b>, and <b>g2_addfield()</b> to create a complete GRIB2 message.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition at line <b>40</b> of file <b>g2_gribend.c</b>.</p>
<p>References <b>G2_ADD_MSG_COMPLETE</b>, <b>G2_ADD_MSG_INIT</b>, <b>G2_BAD_SEC</b>, <b>G2_BAD_SEC_COUNTS</b>, <b>g2c_check_msg()</b>, <b>G2C_EMSGCOMPLETE</b>, <b>G2C_ENOTGRIB</b>, <b>gbit()</b>, and <b>sbit()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
