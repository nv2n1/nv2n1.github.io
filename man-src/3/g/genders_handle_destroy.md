---
title: "genders_handle_destroy(3)"
name: "genders_handle_destroy"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genders_handle_destroy/"
description: "genders_handle_destroy – destroys a genders handle"
---

<p>genders_handle_destroy – destroys a genders handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;genders.h&gt;
int genders_handle_destroy(genders_t handle);</code></pre><h2>DESCRIPTION</h2>
<p><b>genders_handle_destroy()</b> destroys the genders handle pointed to by <i>handle</i> and frees all allocated memory associated with it.</p> <h2>RETURN VALUES</h2>
<p>On success, 0 is returned. On error, -1 is returned, and an error code is returned in <i>handle</i>. The error code can be retrieved via <b>genders_errnum</b>(3) , and a description of the error code can be retrieved via <b>genders_strerror</b>(3). Error codes are defined in genders.h.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>GENDERS_ERR_NULLHANDLE</b></dt> 
<dd>The <i>handle</i> parameter is NULL. The genders handle must be created with <b>genders_handle_create</b>(3).</dd> 
<dt><b>GENDERS_ERR_MAGIC</b></dt> 
<dd><i>handle</i> has an incorrect magic number. <i>handle</i> does not point to a genders handle or <i>handle</i> has already been destroyed.</dd>
</dl> <h2>FILES</h2>
<p>/usr/include/genders.h</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libgenders/">libgenders</a>(3), genders_handle_create(3), genders_load_data(3), genders_errnum(3), genders_strerror(3)</p>
