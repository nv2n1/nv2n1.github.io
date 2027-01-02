---
title: "genders_index_attrvals(3)"
name: "genders_index_attrvals"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genders_index_attrvals/"
description: "genders_index_attrvals – internally index attribute values in genders"
---

<p>genders_index_attrvals – internally index attribute values in genders</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;genders.h&gt;
int genders_index_attrvals(genders_t handle, const char *attr);</code></pre><h2>DESCRIPTION</h2>
<p><b>genders_index_attrvals()</b> internally indexes attribute values in a genders handle so that genders searches can be done more quickly in the <b>genders_getnodes</b>(3) and <b>genders_isattrval</b>(3) functions.</p>
<p>Only one attribute can be indexed at a time through this function. Subsequent calls to this function with a different attribute will overwrite earlier indexes.</p> <h2>RETURN VALUES</h2>
<p>On success, 0 is returned. On error, -1 is returned, and an error code is returned in <i>handle</i>. The error code can be retrieved via <b>genders_errnum</b>(3) , and a description of the error code can be retrieved via <b>genders_strerror</b>(3). Error codes are defined in genders.h.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>GENDERS_ERR_NULLHANDLE</b></dt> 
<dd>The <i>handle</i> parameter is NULL. The genders handle must be created with <b>genders_handle_create</b>(3).</dd> 
<dt><b>GENDERS_ERR_NOTLOADED</b></dt> 
<dd><b>genders_load_data</b>(3) has not been called to load genders data.</dd> 
<dt><b>GENDERS_ERR_PARAMETERS</b></dt> 
<dd>An incorrect parameter has been passed in.</dd> 
<dt><b>GENDERS_ERR_NOTFOUND</b></dt> 
<dd>The attribute pointed to by <i>attr</i> cannot be found in the genders file.</dd> 
<dt><b>GENDERS_ERR_OUTMEM</b></dt> 
<dd><b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) has failed internally, system is out of memory.</dd> 
<dt><b>GENDERS_ERR_MAGIC</b></dt> 
<dd><i>handle</i> has an incorrect magic number. <i>handle</i> does not point to a genders handle or <i>handle</i> has been destroyed by <b>genders_handle_destroy</b>(3).</dd> 
<dt><b>GENDERS_ERR_INTERNAL</b></dt> 
<dd>An internal system error has occurred.</dd>
</dl> <h2>FILES</h2>
<p>/usr/include/genders.h</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libgenders/">libgenders</a>(3), genders_handle_create(3), genders_load_data(3), genders_getnodes(3), genders_isattrval(3), genders_errnum(3), genders_strerror(3)</p>
