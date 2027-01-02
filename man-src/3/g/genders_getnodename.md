---
title: "genders_getnodename(3)"
name: "genders_getnodename"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genders_getnodename/"
description: "genders_getnodename – get the current node name"
---

<p>genders_getnodename – get the current node name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;genders.h&gt;
int genders_getnodename(genders_t handle, char *node, int len);</code></pre><h2>DESCRIPTION</h2>
<p><b>genders_getnodename()</b> retrieves the name of the node that the function is being called from. The node name returned is the shortened hostname of the node and is stored in the buffer pointed to be <i>node</i>. <i>len</i> should indicate the length of the buffer. The node returned by <b>genders_getnodename()</b> is the shortened hostname of the node.</p>
<p>To avoid passing in a buffer that is not large enough to store the node name, <b>genders_getmaxnodelen</b>(3) should be used to determine the minimum buffer size that should be used.</p> <h2>RETURN VALUES</h2>
<p>On success, 0 is returned. On error, -1 is returned, and an error code is returned in <i>handle</i>. The error code can be retrieved via <b>genders_errnum</b>(3) , and a description of the error code can be retrieved via <b>genders_strerror</b>(3). Error codes are defined in genders.h.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>GENDERS_ERR_NULLHANDLE</b></dt> 
<dd>The <i>handle</i> parameter is NULL. The genders handle must be created with <b>genders_handle_create</b>(3).</dd> 
<dt><b>GENDERS_ERR_NOTLOADED</b></dt> 
<dd><b>genders_load_data</b>(3) has not been called to load genders data.</dd> 
<dt><b>GENDERS_ERR_OVERFLOW</b></dt> 
<dd>The buffer pointed to by <i>node</i> is not large enough to store the node name.</dd> 
<dt><b>GENDERS_ERR_PARAMETERS</b></dt> 
<dd>An incorrect parameter has been passed in.</dd> 
<dt><b>GENDERS_ERR_MAGIC</b></dt> 
<dd><i>handle</i> has an incorrect magic number. <i>handle</i> does not point to a genders handle or <i>handle</i> has been destroyed by <b>genders_handle_destroy</b>(3).</dd>
</dl> <h2>FILES</h2>
<p>/usr/include/genders.h</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libgenders/">libgenders</a>(3), genders_handle_create(3), genders_load_data(3), genders_getmaxnodelen(3), genders_errnum(3), genders_strerror(3)</p>
