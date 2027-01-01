---
title: "g2_unpack2.c(3)"
name: "g2_unpack2-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2_unpack2-c/"
description: "g2_unpack2.c – Unpack Section 2 (Local Use Section) of a GRIB2 message."
---

<p>g2_unpack2.c – Unpack Section 2 (Local Use Section) of a GRIB2 message.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>g2int g2_unpack2 (unsigned char *cgrib, g2int *iofst, g2int *lencsec2, unsigned char **csec2) Unpack Section 2 (Local Use Section) of a GRIB2 message.</p><h2>Detailed Description</h2>
<p>Unpack Section 2 (Local Use Section) of a GRIB2 message.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition in file <b>g2_unpack2.c</b>.</p> <h2>Function Documentation</h2> <h3><b>g2int</b> g2_unpack2 (unsigned char * cgrib, <b>g2int</b> * iofst, <b>g2int</b> * lencsec2, unsigned char ** csec2)</h3>
<p>Unpack Section 2 (Local Use Section) of a GRIB2 message.</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2002-10-31 Gilbert Initial 2008-12-23 Wesley Initialize lencsec2 Length of Local Use data 2010-08-05 Vuong If section 2 has zero length, ierr=0</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> char array containing Section 2 of the GRIB2 message.
<br/>
<i>iofst</i> Pointer that contains the bit offset for the beginning of Section 2 in cgrib. The modified version will be returned.
<br/>
<i>lencsec2</i> Length (in octets) of Local Use data.
<br/>
<i>csec2</i> Pointer to a pointer that will get an allocated array containing local use data. This memory must be freed by the caller.</p>
<p><b>Returns</b></p> <ul> <li><b>G2_NO_ERROR</b> No error.</li> <li><b>G2_UNPACK_BAD_SEC</b> Array passed had incorrect section number.</li> <li><b>G2_UNPACK_NO_MEM</b> Memory allocation error.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition at line <b>37</b> of file <b>g2_unpack2.c</b>.</p>
<p>References <b>G2_NO_ERROR</b>, <b>G2_UNPACK_BAD_SEC</b>, <b>G2_UNPACK_NO_MEM</b>, and <b>gbit()</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
