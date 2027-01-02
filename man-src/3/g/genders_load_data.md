---
title: "genders_load_data(3)"
name: "genders_load_data"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genders_load_data/"
description: "genders_load_data – read and parse a genders file"
---

<p>genders_load_data – read and parse a genders file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;genders.h&gt;
int genders_load_data(genders_t handle, const char *filename);</code></pre><h2>DESCRIPTION</h2>
<p><b>genders_load_data()</b> read and parses the genders file indicated by <i>filename</i>. If <i>filename</i> is NULL, <b>genders_load_data()</b> will attempt to read and parse the default genders file defined by <b>GENDERS_DEFAULT_FILE</b>. <i>handle</i> is a genders handle created by <b>genders_handle_create</b>(3).</p>
<p>After <b>genders_load_data()</b> is called, information about the genders file is stored in the genders handle passed in. This information is used by other genders C API functions. All future use of <i>handle</i> with other genders C API functions will be directly associated with the genders file indicated by <i>filename</i> (or the default genders file if <i>filename</i> is NULL).</p> <h2>RETURN VALUES</h2>
<p>On success, 0 is returned. On error, -1 is returned, and an error code is returned in <i>handle</i>. The error code can be retrieved via <b>genders_errnum</b>(3) , and a description of the error code can be retrieved via <b>genders_strerror</b>(3). Error codes are defined in genders.h.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>GENDERS_ERR_NULLHANDLE</b></dt> 
<dd>The <i>handle</i> parameter is NULL. The genders handle must be created with <b>genders_handle_create</b>(3).</dd> 
<dt><b>GENDERS_ERR_OPEN</b></dt> 
<dd>The genders file indicated by <i>filename</i> cannot be opened for reading.</dd> 
<dt><b>GENDERS_ERR_READ</b></dt> 
<dd>Error reading the genders file indicated by <i>filename</i>.</dd> 
<dt><b>GENDERS_ERR_PARSE</b></dt> 
<dd>The genders file indicated by <i>filename</i> is incorrectly formatted.</dd> 
<dt><b>GENDERS_ERR_ISLOADED</b></dt> 
<dd><b>genders_load_data</b>(3) has already been called with <i>handle</i>.</dd> 
<dt><b>GENDERS_ERR_OVERFLOW</b></dt> 
<dd>A line in the genders database exceeds the maximum allowed length.</dd> 
<dt><b>GENDERS_ERR_OUTMEM</b></dt> 
<dd><b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) has failed internally, system is out of memory.</dd> 
<dt><b>GENDERS_ERR_MAGIC</b></dt> 
<dd><i>handle</i> has an incorrect magic number. <i>handle</i> does not point to a genders handle or <i>handle</i> has been destroyed by <b>genders_handle_destroy</b>(3).</dd> 
<dt><b>GENDERS_ERR_INTERNAL</b></dt> 
<dd>An internal system error has occurred.</dd>
</dl> <h2>FILES</h2>
<p>/usr/include/genders.h</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libgenders/">libgenders</a>(3), genders_handle_create(3), genders_handle_destroy(3), genders_errnum(3), genders_strerror(3)</p>
