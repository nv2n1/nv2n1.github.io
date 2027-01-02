---
title: "genders_getattr(3)"
name: "genders_getattr"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genders_getattr/"
description: "genders_getattr – get attributes from a genders file"
---

<p>genders_getattr – get attributes from a genders file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;genders.h&gt;
int genders_getattr(genders_t handle, char *attrs[], char *vals[], int len, const char *node);</code></pre><h2>DESCRIPTION</h2>
<p><b>genders_getattr()</b> gets the attributes and values for the node pointed to by <i>node</i>. If <i>node</i> is NULL, attributes and values are retrieved for the current node. The attributes are stored in the attribute list pointed to by <i>attrs</i> and the attribute values are stored in <i>vals</i>. If attribute values are not desired, <i>vals</i> can be set to NULL. <i>len</i> should indicate the number of elements that can be stored in both the attribute list and attribute values list.</p>
<p>To avoid passing in a list that is not large enough to store all the attributes and attribute values, <b>genders_getmaxattrs</b>(3) should be used to determine the minimum number of elements <i>attrs</i> and <i>vals</i> should be able to store. <b>genders_attrlist_create</b>(3) and <b>genders_vallist_create</b>(3) could be used to create lists that are guaranteed to be large enough to store all attributes and attribute values.</p> <h2>RETURN VALUES</h2>
<p>On success, the number of attributes stored in <i>attrs</i> is returned. On error, -1 is returned, and an error code is returned in <i>handle</i>. The error code can be retrieved via <b>genders_errnum</b>(3) , and a description of the error code can be retrieved via <b>genders_strerror</b>(3). Error codes are defined in genders.h.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>GENDERS_ERR_NULLHANDLE</b></dt> 
<dd>The <i>handle</i> parameter is NULL. The genders handle must be created with <b>genders_handle_create</b>(3).</dd> 
<dt><b>GENDERS_ERR_NOTLOADED</b></dt> 
<dd><b>genders_load_data</b>(3) has not been called to load genders data.</dd> 
<dt><b>GENDERS_ERR_OVERFLOW</b></dt> 
<dd>The list pointed to by <i>attrs</i> or <i>vals</i> is not large enough to store all the attributes or attribute values.</dd> 
<dt><b>GENDERS_ERR_PARAMETERS</b></dt> 
<dd>An incorrect parameter has been passed in.</dd> 
<dt><b>GENDERS_ERR_NULLPTR</b></dt> 
<dd>A null pointer has been found in the list passed in.</dd> 
<dt><b>GENDERS_ERR_NOTFOUND</b></dt> 
<dd>The node pointed to by <i>node</i> cannot be found in the genders file or if <i>node</i>=NULL, the machine genders is running on is not listed in the genders database.</dd> 
<dt><b>GENDERS_ERR_MAGIC</b></dt> 
<dd><i>handle</i> has an incorrect magic number. <i>handle</i> does not point to a genders handle or <i>handle</i> has been destroyed by <b>genders_handle_destroy</b>(3).</dd>
</dl> <h2>FILES</h2>
<p>/usr/include/genders.h</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libgenders/">libgenders</a>(3), genders_handle_create(3), genders_load_data(3), genders_getmaxattrs(3), genders_attrlist_create(3), genders_vallist_create(3), genders_errnum(3), genders_strerror(3)</p>
