---
title: "g2_unpack4.c(3)"
name: "g2_unpack4-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2_unpack4-c/"
description: "g2_unpack4.c – Unpack Section 4 (Product Definition Section) of a GRIB2 message."
---

<p>g2_unpack4.c – Unpack Section 4 (Product Definition Section) of a GRIB2 message.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>g2int g2_unpack4 (unsigned char *cgrib, g2int *iofst, g2int *ipdsnum, g2int **ipdstmpl, g2int *mappdslen, float **coordlist, g2int *numcoord) Unpack Section 4 (Product Definition Section) of a GRIB2 message.</p><h2>Detailed Description</h2>
<p>Unpack Section 4 (Product Definition Section) of a GRIB2 message.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition in file <b>g2_unpack4.c</b>.</p> <h2>Function Documentation</h2> <h3><b>g2int</b> g2_unpack4 (unsigned char * cgrib, <b>g2int</b> * iofst, <b>g2int</b> * ipdsnum, <b>g2int</b> ** ipdstmpl, <b>g2int</b> * mappdslen, float ** coordlist, <b>g2int</b> * numcoord)</h3>
<p>Unpack Section 4 (Product Definition Section) of a GRIB2 message.</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2002-10-31 Gilbert Initial 2009-01-14 Vuong Changed structure name template to gtemplate</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> Array containing Section 4 of the GRIB2 message.
<br/>
<i>iofst</i> Bit offset of the beginning of Section 4 in cgrib. Returned with updated bit offset.
<br/>
<i>ipdsnum</i> Product Definition Template Number (see Table 4.0).
<br/>
<i>ipdstmpl</i> Pointer that gets an integer array containing the data values for the Product Definition Template specified by ipdsnum.
<br/>
<i>mappdslen</i> Number of elements in ipdstmpl - i.e. number of entries in Product Defintion Template specified by ipdsnum.
<br/>
<i>coordlist</i> Pointer that gets an array containing floating point values intended to document the vertical discretisation associated to model data on hybrid coordinate vertical levels.
<br/>
<i>numcoord</i> number of values in array coordlist.</p>
<p><b>Returns</b></p> <ul> <li><b>G2_NO_ERROR</b> No error.</li> <li><b>G2_UNPACK_BAD_SEC</b> Array passed had incorrect section number.</li> <li><b>G2_UNPACK4_BAD_PDT</b> message contains an undefined Product Definition Template.</li> <li><b>G2_UNPACK_NO_MEM</b> Memory allocation error.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition at line <b>45</b> of file <b>g2_unpack4.c</b>.</p>
<p>References <b>gtemplate::ext</b>, <b>gtemplate::extlen</b>, <b>extpdstemplate()</b>, <b>G2_NO_ERROR</b>, <b>G2_UNPACK4_BAD_PDT</b>, <b>G2_UNPACK_BAD_SEC</b>, <b>G2_UNPACK_NO_MEM</b>, <b>gbit()</b>, <b>gbits()</b>, <b>getpdstemplate()</b>, <b>gtemplate::map</b>, <b>gtemplate::maplen</b>, <b>gtemplate::needext</b>, and <b>rdieee()</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
