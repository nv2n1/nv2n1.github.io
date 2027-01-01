---
title: "g2_unpack3.c(3)"
name: "g2_unpack3-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2_unpack3-c/"
description: "g2_unpack3.c – Unpack Section 3 (Grid Definition Section) of a GRIB2 message."
---

<p>g2_unpack3.c – Unpack Section 3 (Grid Definition Section) of a GRIB2 message.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>g2int g2_unpack3 (unsigned char *cgrib, g2int *iofst, g2int **igds, g2int **igdstmpl, g2int *mapgridlen, g2int **ideflist, g2int *idefnum) Unpack Section 3 (Grid Definition Section) of a GRIB2 message.</p><h2>Detailed Description</h2>
<p>Unpack Section 3 (Grid Definition Section) of a GRIB2 message.</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition in file <b>g2_unpack3.c</b>.</p> <h2>Function Documentation</h2> <h3><b>g2int</b> g2_unpack3 (unsigned char * cgrib, <b>g2int</b> * iofst, <b>g2int</b> ** igds, <b>g2int</b> ** igdstmpl, <b>g2int</b> * mapgridlen, <b>g2int</b> ** ideflist, <b>g2int</b> * idefnum)</h3>
<p>Unpack Section 3 (Grid Definition Section) of a GRIB2 message.</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2002-10-31 Gilbert Initial 2009-01-14 Vuong Changed structure name template to gtemplate</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> Char array ontaining Section 3 of the GRIB2 message.
<br/>
<i>iofst</i> Pointer to <b>g2int</b> which contains the bit offset for the beginning of Section 3 in cgrib.
<br/>
<i>igds</i> Pointer to a pointer which will get a pointer to memory allocated for the GDS array, of length 5. The array will contain information read from the appropriate GRIB Grid Definition Section 3 for the field being returned.</p><ul> <li>igds[0] Source of grid definition (see Table 3.0).</li> <li>igds[1] Number of grid points in the defined grid.</li> <li>igds[2] Number of octets needed for each additional grid points definition. Used to define number of points in each row (or column) for non-regular grids. = 0, if using regular grid.</li> <li>igds[3] Interpretation of list for optional points definition. (See Table 3.11)</li> <li>igds[4] Grid Definition Template Number (see Table 3.1).</li>
</ul>
<p><i>igdstmpl</i> Pointer a pointer to <b>g2int</b>, which will get a pointer to an allocated array that contians containing the data values from the Grid Definition Template specified by igds[4]. <br/> <i>mapgridlen</i> A pointer tat gets the number of elements in igdstmpl. i.e. number of entries in Grid Defintion Template specified by igds[4]. <br/> <i>ideflist</i> (Used if igds[2] .ne. 0) Pointer to integer array containing the number of grid points contained in each row (or column). <br/> <i>idefnum</i> (Used if igds[2] != 0.) A pointer that gets the number of entries in array ideflist - i.e. number of rows (or columns) for which optional grid points are defined.</p> <p><b>Returns</b></p> <ul> <li><b>G2_NO_ERROR</b> No error.</li> <li><b>G2_UNPACK_BAD_SEC</b> Array passed had incorrect section number.</li> <li><b>G2_UNPACK3_BAD_GDT</b> message contains an undefined Grid Definition Template.</li> <li><b>G2_UNPACK_NO_MEM</b> Memory allocation error.</li>
</ul> <p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2002-10-31</p>
<p>Definition at line <b>62</b> of file <b>g2_unpack3.c</b>.</p>
<p>References <b>gtemplate::ext</b>, <b>extgridtemplate()</b>, <b>gtemplate::extlen</b>, <b>G2_NO_ERROR</b>, <b>G2_UNPACK3_BAD_GDT</b>, <b>G2_UNPACK_BAD_SEC</b>, <b>G2_UNPACK_NO_MEM</b>, <b>gbit()</b>, <b>gbits()</b>, <b>getgridtemplate()</b>, <b>gtemplate::map</b>, <b>gtemplate::maplen</b>, and <b>gtemplate::needext</b>.</p>
<p>Referenced by <b>g2_getfld()</b>, <b>getdim()</b>, and <b>getpoly()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
