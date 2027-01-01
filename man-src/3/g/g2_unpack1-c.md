---
title: "g2_unpack1.c(3)"
name: "g2_unpack1-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2_unpack1-c/"
description: "g2_unpack1.c – Unpack Section 1 (Identification Section) of a GRIB2 message."
---

<p>g2_unpack1.c – Unpack Section 1 (Identification Section) of a GRIB2 message.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>g2int g2_unpack1 (unsigned char *cgrib, g2int *iofst, g2int **ids, g2int *idslen) Unpacks Section 1 - Identification Section of a GRIB2 message.</p><h2>Detailed Description</h2>
<p>Unpack Section 1 (Identification Section) of a GRIB2 message.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-29</p>
<p>Definition in file <b>g2_unpack1.c</b>.</p> <h2>Function Documentation</h2> <h3><b>g2int</b> g2_unpack1 (unsigned char * cgrib, <b>g2int</b> * iofst, <b>g2int</b> ** ids, <b>g2int</b> * idslen)</h3>
<p>Unpacks Section 1 - Identification Section of a GRIB2 message.</p>
<p><b>Parameters</b></p>
<p><i>cgrib</i> char array containing Section 1 of the GRIB2 message.
<br/>
<i>iofst</i> Bit offset for the beginning of Section 1 in cgrib.
<br/>
<i>ids</i> Pointer that gets an array which contians the information read from Section 1, the Identification section. This array is allocated by this function, and must be freed by caller (using <b>g2_free()</b>).</p><ul> <li>ids[0] Identification of originating Centre (see Table 0).</li> <li>ids[1] Identification of originating Sub-centre (see Table C).</li> <li>ids[2] GRIB Master Tables Version Number (see Table 1.0).</li> <li>ids[3] GRIB Local Tables Version Number (see Table 1.1).</li> <li>ids[4] Significance of Reference Time (see Table 1.2).</li> <li>ids[5] Year (4 digits)</li> <li>ids[6] Month</li> <li>ids[7] Day</li> <li>ids[8] Hour</li> <li>ids[9] Minute</li> <li>ids[10] Second</li> <li>ids[11] Production status of processed data (see Table 1.3).</li> <li>ids[12] Type of processed data (see Table 1.4).</li>
</ul>
<p><i>idslen</i> Number of elements in ids.</p> <p><b>Returns</b></p> <ul> <li><b>G2_NO_ERROR</b> No error.</li> <li><b>G2_UNPACK_BAD_SEC</b> Array passed is not section 1.</li> <li><b>G2_UNPACK_NO_MEM</b> memory allocation error.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-29</p>
<p>Definition at line <b>55</b> of file <b>g2_unpack1.c</b>.</p>
<p>References <b>G2_NO_ERROR</b>, <b>G2_UNPACK_BAD_SEC</b>, <b>G2_UNPACK_NO_MEM</b>, and <b>gbit()</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
