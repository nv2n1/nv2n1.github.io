---
title: "genders_parse(3)"
name: "genders_parse"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genders_parse/"
description: "genders_parse – determine errors with a genders file"
---

<p>genders_parse – determine errors with a genders file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;genders.h&gt;
int genders_parse(genders_t handle, const char *filename, FILE *stream);</code></pre><h2>DESCRIPTION</h2>
<p><b>genders_parse()</b> parses the genders file indicated by <i>filename</i> and outputs information to <i>stream</i> about parse errors in the genders file. If <i>filename</i> is NULL, the default genders file will be checked. If <i>stream</i> is NULL, information will be output to standard error.</p> <h2>RETURN VALUES</h2>
<p>On success, the number of parse errors discovered is returned. If there are no errors, 0 is returned. On error, -1 is returned, and an error code is returned in <i>handle</i>. The error code can be retrieved via <b>genders_errnum</b>(3) , and a description of the error code can be retrieved via <b>genders_strerror</b>(3). Error codes are defined in genders.h.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>GENDERS_ERR_NULLHANDLE</b></dt> 
<dd>The <i>handle</i> parameter is NULL. The genders handle must be created with <b>genders_handle_create</b>(3).</dd> 
<dt><b>GENDERS_ERR_OPEN</b></dt> 
<dd>The genders file indicated by <i>filename</i> cannot be opened for reading.</dd> 
<dt><b>GENDERS_ERR_OVERFLOW</b></dt> 
<dd>A line in the genders database exceeds the maximum allowed length.</dd> 
<dt><b>GENDERS_ERR_MAGIC</b></dt> 
<dd><i>handle</i> has an incorrect magic number. <i>handle</i> does not point to a genders handle or <i>handle</i> has been destroyed by <b>genders_handle_destroy</b>(3).</dd>
</dl> <h2>FILES</h2>
<p>/usr/include/genders.h</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libgenders/">libgenders</a>(3), genders_handle_create(3), genders_errnum(3), genders_strerror(3)</p>
