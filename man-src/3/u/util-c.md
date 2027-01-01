---
title: "util.c(3)"
name: "util-c"
section: "3"
letter: "u"
url: "/docs/linux/man/3-util-c/"
description: "util.c – Internal utility functions for the g2c library."
---

<p>util.c – Internal utility functions for the g2c library.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdarg.h&gt;</code></pre><h3>Functions</h3><p>EXTERN_MUTEX (m) If pthreads are enabled, use externally-defined mutex for thread-safety. int g2c_check_msg (unsigned char *cgrib, g2int *lencurr, int verbose, int from) Check for 'GRIB' at the beginning of a GRIB message, and check to see if the message is already terminated with '7777'. int g2c_set_log_level (int new_level) Use this to set the global log level.</p><h2>Detailed Description</h2>
<p>Internal utility functions for the g2c library.</p>

<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Nov 11, 2021</p>
<p>Definition in file <b>util.c</b>.</p> <h2>Function Documentation</h2> <h3>EXTERN_MUTEX (m )</h3>
<p>If pthreads are enabled, use externally-defined mutex for thread-safety.</p> <h3>int g2c_check_msg (unsigned char * cgrib, <b>g2int</b> * lencurr, int verbose, int from)</h3>
<p>Check for 'GRIB' at the beginning of a GRIB message, and check to see if the message is already terminated with '7777'. On rare occasions, the last 4 bytes of section 7 (data section) can be the GRIB terminating string of '7777'. This function accommodates for this by tracking which function called <b>g2c_check_msg()</b> via the from argument (see below).</p>

<p><b>Parameters</b></p>
<p><i>cgrib</i> Buffer that contains the GRIB message.
<br/>
<i>lencurr</i> Pointer that gets the length of the GRIB message.
<br/>
<i>verbose</i> If non-zero, print any error messages to stdout.
<br/>
<i>from</i> Mapping of where this function was called from.</p><ul> <li>1 = From <b>g2_addlocal()</b></li> <li>2 = From <b>g2_addgrid()</b></li> <li>3 = From <b>g2_addfield()</b></li> <li>4 = From <b>g2_gribend()</b></li>
</ul> <p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_ENOTGRIB</b> GRIB header not found.</li> <li><b>G2C_EMSGCOMPLETE</b> GRIB message already complete.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>Nov 11, 2021</p>
<p><b>Author</b></p>
<p>Eric Engle</p>
<p>Definition at line <b>41</b> of file <b>util.c</b>.</p>
<p>References <b>G2C_EMSGCOMPLETE</b>, <b>G2C_ENOTGRIB</b>, <b>G2C_NOERROR</b>, <b>gbit()</b>, <b>MUTEX_LOCK</b>, and <b>MUTEX_UNLOCK</b>.</p>
<p>Referenced by <b>g2_addfield()</b>, <b>g2_addgrid()</b>, <b>g2_addlocal()</b>, and <b>g2_gribend()</b>.</p> <h3>int g2c_set_log_level (int new_level)</h3>
<p>Use this to set the global log level. Settings:</p>
<ul> <li>-1 turn off all logging.</li> <li>0 show only errors.</li> <li>1 output useful as verbose to utilities.</li> <li>2 or 3 shows some/all calls to top-level functions.</li> <li>4+ ever greater levels of detail.</li>
</ul>
<p>If logging is not enabled when building NCEPLIBS-g2c, this function will do nothing.</p>

<p><b>Parameters</b></p>
<p><i>new_level</i> The new logging level.</p>
<p><b>Returns</b></p>
<p><b>G2C_NOERROR</b> No error.</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p>Definition at line <b>165</b> of file <b>util.c</b>.</p>
<p>References <b>G2C_NOERROR</b>, and <b>LOG</b>.</p>
<p>Referenced by <b>main()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
