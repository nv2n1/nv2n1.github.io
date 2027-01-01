---
title: "getpoly.c(3)"
name: "getpoly-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getpoly-c/"
description: "getpoly.c – Return the J, K, and M pentagonal resolution parameters specified in a GRIB Grid Definition Section used spherical harmonic coefficients using GDT 5.50 through 5.53."
---

<p>getpoly.c – Return the J, K, and M pentagonal resolution parameters specified in a GRIB Grid Definition Section used spherical harmonic coefficients using GDT 5.50 through 5.53.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>g2int getpoly (unsigned char *csec3, g2int *jj, g2int *kk, g2int *mm) This subroutine returns the J, K, and M pentagonal resolution parameters specified in a GRIB Grid Definition Section (GDS) used spherical harmonic coefficients using GDT 5.50 through 5.53.</p><h2>Detailed Description</h2>
<p>Return the J, K, and M pentagonal resolution parameters specified in a GRIB Grid Definition Section used spherical harmonic coefficients using GDT 5.50 through 5.53.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-12-11</p>
<p>Definition in file <b>getpoly.c</b>.</p> <h2>Function Documentation</h2> <h3><b>g2int</b> getpoly (unsigned char * csec3, <b>g2int</b> * jj, <b>g2int</b> * kk, <b>g2int</b> * mm)</h3>
<p>This subroutine returns the J, K, and M pentagonal resolution parameters specified in a GRIB Grid Definition Section (GDS) used spherical harmonic coefficients using GDT 5.50 through 5.53. If 51 - complex data spectral packing is used as the data representation template number (see Table 5.0), then the Grid Definition Template Number in section 3 should be one of:</p>
<ul> <li>50: Spherical Harmonic Coefficients (See Template 3.50)</li> <li>51: Rotated Spherical Harmonic Coefficients (See Template 3.51)</li> <li>52: Stretched Spherical Harmonic Coefficients (See Template 3.52)</li> <li>53: Rotated and Stretched Spherical Harmonic Coefficients (See Template 3.53)</li>
</ul>
<p><b>Parameters</b></p>
<p><i>csec3</i> Character array that contains the packed GRIB2 GDS.
<br/>
<i>jj</i> J pentagonal resolution parameter.
<br/>
<i>kk</i> K pentagonal resolution parameter.
<br/>
<i>mm</i> M pentagonal resolution parameter.</p>
<p><b>Returns</b></p>
<p>always returns 0.</p>
<p><b>Note</b></p>
<p>Returns jj, kk, and mm set to zero, if grid template not recognized.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-12-11</p>
<p>Definition at line <b>40</b> of file <b>getpoly.c</b>.</p>
<p>References <b>g2_unpack3()</b>.</p>
<p>Referenced by <b>g2_addfield()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
