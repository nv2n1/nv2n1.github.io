---
title: "genders_getmaxattrlen(3)"
name: "genders_getmaxattrlen"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genders_getmaxattrlen/"
description: "genders_getnumnodes, genders_getnumattrs, genders_getmaxattrs, genders_getmaxnodelen, genders_getmaxattrlen, genders_getmaxvallen – genders statistics routines"
---

<p>genders_getnumnodes, genders_getnumattrs, genders_getmaxattrs, genders_getmaxnodelen, genders_getmaxattrlen, genders_getmaxvallen – genders statistics routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;genders.h&gt;
int genders_getnumnodes(genders_t handle);
int genders_getnumattrs(genders_t handle);
int genders_getmaxattrs(genders_t handle);
int genders_getmaxnodelen(genders_t handle);
int genders_getmaxattrlen(genders_t handle);
int genders_getmaxvallen(genders_t handle);</code></pre><h2>DESCRIPTION</h2>
<p><b>genders_getnumnodes()</b>, <b>genders_getnumattrs()</b>, <b>genders_getmaxattrs()</b>, <b>genders_getmaxnodelen()</b>, <b>genders_getmaxattrlen()</b>, and <b>genders_getmaxvallen()</b> get statistics about the genders file associated with <i>handle</i>.</p>
<p><b>genders_getnumnodes()</b> returns the number of nodes stored in the genders file.</p>
<p><b>genders_getnumattrs()</b> returns the number of attributes listed in the genders file.</p>
<p><b>genders_getmaxattrs()</b> returns the maximum number of attributes listed with a node in the genders file.</p>
<p><b>genders_getmaxnodelen()</b> returns the maximum length of any node listed in the genders file.</p>
<p><b>genders_getmaxattrlen()</b> returns the maximum length of any attribute listed in the genders file.</p>
<p><b>genders_getmaxvallen()</b> returns the maximum length of any attribute value listed in the genders file.</p>
<p>In general, <b>genders_getnumnodes()</b>, <b>genders_getnumattrs()</b>, <b>genders_getmaxattrs()</b>, <b>genders_getmaxnodelen()</b>, <b>genders_getmaxattrlen()</b>, and <b>genders_getmaxvallen()</b> are used so a programmer can dynamically allocate a proper amount of memory to store genders file information in.</p> <h2>RETURN VALUES</h2>
<p>On success, 0 is returned. On error, -1 is returned, and an error code is returned in <i>handle</i>. The error code can be retrieved via <b>genders_errnum</b>(3) , and a description of the error code can be retrieved via <b>genders_strerror</b>(3). Error codes are defined in genders.h.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>GENDERS_ERR_NULLHANDLE</b></dt> 
<dd>The <i>handle</i> parameter is NULL. The genders handle must be created with <b>genders_handle_create</b>(3).</dd> 
<dt><b>GENDERS_ERR_NOTLOADED</b></dt> 
<dd><b>genders_load_data</b>(3) has not been called to load genders data.</dd> 
<dt><b>GENDERS_ERR_MAGIC</b></dt> 
<dd><i>handle</i> has an incorrect magic number. <i>handle</i> does not point to a genders handle or <i>handle</i> has been destroyed by <b>genders_handle_destroy</b>(3).</dd>
</dl> <h2>FILES</h2>
<p>/usr/include/genders.h</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libgenders/">libgenders</a>(3), genders_handle_create(3), genders_load_data(3), genders_errnum(3), genders_strerror(3)</p>
