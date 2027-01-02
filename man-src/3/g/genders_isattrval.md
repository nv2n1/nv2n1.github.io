---
title: "genders_isattrval(3)"
name: "genders_isattrval"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genders_isattrval/"
description: "genders_isnode, genders_isattr, genders_isattrval – node, attribute, value check routines"
---

<p>genders_isnode, genders_isattr, genders_isattrval – node, attribute, value check routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;genders.h&gt;
int genders_isnode(genders_t handle, const char *node);
int genders_isattr(genders_t handle, const char *attr);
int genders_isattrval(genders_t handle, const char *attr, const char *val);</code></pre><h2>DESCRIPTION</h2>
<p><b>genders_isnode()</b> tests if the node pointed to by <i>node</i> is listed in the genders file. If <i>node</i> is NULL, the current node is tested.</p>
<p><b>genders_isattr()</b> tests if the attribute pointed to by <i>attr</i> is listed for some node in the genders file.</p>
<p><b>genders_isattrval()</b> tests if the attribute pointed to by <i>attr</i> is equal to the value pointed to by <i>val</i> for some node in the genders file.</p> <h2>RETURN VALUES</h2>
<p>For <b>genders_isnode()</b>, if <i>node</i> is listed in the genders file, 1 is returned. If it is not listed, 0 is returned.</p>
<p>For <b>genders_isattr()</b>, if <i>attr</i> is listed in the genders file, 1 is returned. If it is not listed, 0 is returned.</p>
<p>For <b>genders_isattrval()</b>, if <i>attr</i>=<i>val</i> is listed in the genders file, 1 is returned. If it is not listed, 0 is returned.</p>
<p>On error, all three return -1 and an error code is returned in <i>handle</i>. The error code can be retrieved via <b>genders_errnum</b>(3) , and a description of the error code can be retrieved via <b>genders_strerror</b>(3). Error codes are defined in genders.h.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>GENDERS_ERR_NULLHANDLE</b></dt> 
<dd>The <i>handle</i> parameter is NULL. The genders handle must be created with <b>genders_handle_create</b>(3).</dd> 
<dt><b>GENDERS_ERR_NOTLOADED</b></dt> 
<dd><b>genders_load_data</b>(3) has not been called to load genders data.</dd> 
<dt><b>GENDERS_ERR_PARAMETERS</b></dt> 
<dd>An incorrect parameter has been passed in.</dd> 
<dt><b>GENDERS_ERR_MAGIC</b></dt> 
<dd><i>handle</i> has an incorrect magic number. <i>handle</i> does not point to a genders handle or <i>handle</i> has been destroyed by <b>genders_handle_destroy</b>(3).</dd>
</dl> <h2>FILES</h2>
<p>/usr/include/genders.h</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libgenders/">libgenders</a>(3), genders_handle_create(3), genders_load_data(3), genders_errnum(3), genders_strerror(3)</p>
