---
title: "genders_getattr_all(3)"
name: "genders_getattr_all"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genders_getattr_all/"
description: "genders_getattr_all – get all the attributes stored in a genders file"
---

<p>genders_getattr_all – get all the attributes stored in a genders file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;genders.h&gt;
int genders_getattr_all(genders_t handle, char *attrs[], int len);</code></pre><h2>DESCRIPTION</h2>
<p><b>genders_getattr_all()</b> gets all the attributes found in the genders file associated with <i>handle</i>. The attributes are stored in the attribute list pointed to by <i>attrs</i>. <i>len</i> should indicate the number of elements that can be stored in the attribute list.</p>
<p>To avoid passing in a list that is not large enough to store all the attributes, <b>genders_getnumattrs</b>(3) should be used to determine the minimum number of elements <i>attrs</i> should be able to store. <b>genders_attrlist_create</b>(3) could be used to create a list that is guaranteed to be large enough to store all attributes.</p> <h2>RETURN VALUES</h2>
<p>On success, the number of attributes stored in <i>attrs</i> is returned. On error, -1 is returned, and an error code is returned in <i>handle</i>. The error code can be retrieved via <b>genders_errnum</b>(3) , and a description of the error code can be retrieved via <b>genders_strerror</b>(3). Error codes are defined in genders.h.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>GENDERS_ERR_NULLHANDLE</b></dt> 
<dd>The <i>handle</i> parameter is NULL. The genders handle must be created with <b>genders_handle_create</b>(3).</dd> 
<dt><b>GENDERS_ERR_NOTLOADED</b></dt> 
<dd><b>genders_load_data</b>(3) has not been called to load genders data.</dd> 
<dt><b>GENDERS_ERR_OVERFLOW</b></dt> 
<dd>The list pointed to by <i>attrs</i> is not large enough to store all the attributes.</dd> 
<dt><b>GENDERS_ERR_PARAMETERS</b></dt> 
<dd>An incorrect parameter has been passed in.</dd> 
<dt><b>GENDERS_ERR_NULLPTR</b></dt> 
<dd>A null pointer has been found in the list passed in.</dd> 
<dt><b>GENDERS_ERR_MAGIC</b></dt> 
<dd><i>handle</i> has an incorrect magic number. <i>handle</i> does not point to a genders handle or <i>handle</i> has been destroyed by <b>genders_handle_destroy</b>(3).</dd>
</dl> <h2>FILES</h2>
<p>/usr/include/genders.h</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libgenders/">libgenders</a>(3), genders_handle_create(3), genders_load_data(3), genders_getnumattrs(3), genders_attrlist_create(3), genders_errnum(3), genders_strerror(3)</p>
