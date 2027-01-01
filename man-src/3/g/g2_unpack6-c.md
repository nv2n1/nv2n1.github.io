---
title: "g2_unpack6.c(3)"
name: "g2_unpack6-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2_unpack6-c/"
description: "g2_unpack6.c – Unpack Section 6 (Bit-Map Section) of a GRIB2 message."
---

<p>g2_unpack6.c – Unpack Section 6 (Bit-Map Section) of a GRIB2 message.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>g2int g2_unpack6 (unsigned char *cgrib, g2int *iofst, g2int ngpts, g2int *ibmap, g2int **bmap) Unpack Section 6 (Bit-Map Section) of a GRIB2 message.</p><h2>Detailed Description</h2>
<p>Unpack Section 6 (Bit-Map Section) of a GRIB2 message.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition in file <b>g2_unpack6.c</b>.</p> <h2>Function Documentation</h2> <h3><b>g2int</b> g2_unpack6 (unsigned char * cgrib, <b>g2int</b> * iofst, <b>g2int</b> ngpts, <b>g2int</b> * ibmap, <b>g2int</b> ** bmap)</h3>
<p>Unpack Section 6 (Bit-Map Section) of a GRIB2 message.</p>
<p><b>Parameters</b></p>
<p><i>cgrib</i> char array containing Section 6 of the GRIB2 message.
<br/>
<i>iofst</i> Bit offset of the beginning of Section 6 in cgrib.
<br/>
<i>ngpts</i> Number of grid points specified in the bit-map
<br/>
<i>ibmap</i> Bitmap indicator (see Code Table 6.0)</p><ul> <li>0 bitmap applies and is included in Section 6.</li> <li>1-253 Predefined bitmap applies</li> <li>254 Previously defined bitmap applies to this field</li> <li>255 Bit map does not apply to this product.</li>
</ul>
<p><i>bmap</i> Pointer to an integer array containing decoded bitmap. (if ibmap=0)</p> <p><b>Returns</b></p> <ul> <li><b>G2_NO_ERROR</b> No error.</li> <li><b>G2_UNPACK_BAD_SEC</b> Array passed had incorrect section number.</li> <li><b>G2_UNPACK6_BAD_BITMAP</b> Unrecognized pre-defined bit-map.</li> <li><b>G2_UNPACK_NO_MEM</b> Memory allocation error.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition at line <b>32</b> of file <b>g2_unpack6.c</b>.</p>
<p>References <b>G2_NO_ERROR</b>, <b>G2_UNPACK_BAD_SEC</b>, <b>G2_UNPACK_NO_MEM</b>, <b>gbit()</b>, and <b>gbits()</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
