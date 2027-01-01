---
title: "g2c_degrib2.c(3)"
name: "g2c_degrib2-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2c_degrib2-c/"
description: "g2c_degrib2.c – This is a utility to print a summary of a GRIB2 file."
---

<p>g2c_degrib2.c – This is a utility to print a summary of a GRIB2 file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ctype.h&gt;
#include &lt;grib2.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;</code></pre><h3>Functions</h3><p>int main (int argc, char **argv) Compare two GRIB2 files.</p><h2>Detailed Description</h2>
<p>This is a utility to print a summary of a GRIB2 file.</p>

<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>12/29/22</p>
<p>Definition in file <b>g2c_degrib2.c</b>.</p> <h2>Function Documentation</h2> <h3>int main (int argc, char ** argv)</h3>
<p>Compare two GRIB2 files.</p>
<p><b>Parameters</b></p>
<p><i>argc</i> Number of arguments.
<br/>
<i>argv</i> Pointer to array of arguments.</p>
<p><b>Returns</b></p> <ul> <li>0 if files are identical</li> <li>1 otherwise</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>12/29/22</p>
<p>Definition at line <b>24</b> of file <b>g2c_degrib2.c</b>.</p>
<p>References <b>g2c_close()</b>, <b>g2c_degrib2()</b>, <b>G2C_ENOMEM</b>, <b>G2C_ERROR</b>, <b>G2C_NOWRITE</b>, <b>g2c_open()</b>, <b>g2c_open_index()</b>, <b>g2c_set_log_level()</b>, and <b>G2C_VERSION</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
