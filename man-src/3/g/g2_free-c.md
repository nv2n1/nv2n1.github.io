---
title: "g2_free.c(3)"
name: "g2_free-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2_free-c/"
description: "g2_free.c – Free up memory that was allocated for struct gribfield."
---

<p>g2_free.c – Free up memory that was allocated for struct <b>gribfield</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdlib.h&gt;</code></pre><h3>Functions</h3><p>void g2_free (gribfield *gfld) Free memory that was allocated for struct gribfield.</p><h2>Detailed Description</h2>
<p>Free up memory that was allocated for struct <b>gribfield</b>.</p>

<p><b>Author</b></p>
<p>Stephen Gilbeert</p>
<p><b>Date</b></p>
<p>2002-10-28</p>
<p>Definition in file <b>g2_free.c</b>.</p> <h2>Function Documentation</h2> <h3>void g2_free (<b>gribfield</b> * gfld)</h3>
<p>Free memory that was allocated for struct <b>gribfield</b>.</p>
<p><b>Parameters</b></p>
<p><i>gfld</i> pointer to <b>gribfield</b> structure (defined in include file <b>grib2.h</b>) returned from routine <b>g2_getfld()</b>.</p>
<p><b>Note</b></p>
<p>This routine must be called to free up memory used by the decode routine, <b>g2_getfld()</b>, when user no longer needs to reference this data.</p>
<p><b>Author</b></p>
<p>Stephen Gilbeert</p>
<p><b>Date</b></p>
<p>2002-10-28</p>
<p>Definition at line <b>23</b> of file <b>g2_free.c</b>.</p>
<p>References <b>gribfield::bmap</b>, <b>gribfield::coord_list</b>, <b>gribfield::fld</b>, <b>gribfield::idrtmpl</b>, <b>gribfield::idsect</b>, <b>gribfield::igdtmpl</b>, <b>gribfield::ipdtmpl</b>, <b>gribfield::list_opt</b>, and <b>gribfield::local</b>.</p>
<p>Referenced by <b>g2_getfld()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
