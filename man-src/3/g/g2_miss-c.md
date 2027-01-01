---
title: "g2_miss.c(3)"
name: "g2_miss-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2_miss-c/"
description: "g2_miss.c – Check the Data Representation Template to see if missing value management is used, and returns the missing value(s) in the data field."
---

<p>g2_miss.c – Check the Data Representation Template to see if missing value management is used, and returns the missing value(s) in the data field.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'</code></pre><h3>Functions</h3><p>void g2_miss (gribfield *gfld, float *rmiss, int *nmiss) Check the Data Representation Template to see if missing value management is used, and return the missing value(s) in the data field.</p><h2>Detailed Description</h2>
<p>Check the Data Representation Template to see if missing value management is used, and returns the missing value(s) in the data field.</p>

<p><b>Author</b></p>
<p>Stephen Gilbeert</p>
<p><b>Date</b></p>
<p>2004-12-16</p>
<p>Definition in file <b>g2_miss.c</b>.</p> <h2>Function Documentation</h2> <h3>void g2_miss (<b>gribfield</b> * gfld, float * rmiss, int * nmiss)</h3>
<p>Check the Data Representation Template to see if missing value management is used, and return the missing value(s) in the data field.</p>
<p><b>Parameters</b></p>
<p><i>gfld</i> pointer to <b>gribfield</b> structure.
<br/>
<i>rmiss</i> List of the missing values used.
<br/>
<i>nmiss</i> NUmber of the missing values included in the field. rmiss must be allocated in the calling program with enough space hold all the missing values.</p>
<p><b>Author</b></p>
<p>Stephen Gilbeert</p>
<p><b>Date</b></p>
<p>2004-12-16</p>
<p>Definition at line <b>24</b> of file <b>g2_miss.c</b>.</p>
<p>References <b>gribfield::idrtmpl</b>, <b>gribfield::idrtnum</b>, and <b>rdieee()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
