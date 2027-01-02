---
title: "genders_testattrval(3)"
name: "genders_testattrval"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genders_testattrval/"
description: "genders_testattr – test if a node has an attribute"
---

<p>genders_testattr – test if a node has an attribute</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;genders.h&gt;
int genders_testattr(genders_t handle, const char *node, const char *attr, char *val, int len);
int genders_testattrval(genders_t handle, const char *node, const char *attr, const char *val);</code></pre><h2>DESCRIPTION</h2>
<p><b>genders_testattr()</b> tests if the node pointed to by <i>node</i> contains the attribute pointed to by <i>attr</i>. If <i>node</i> is NULL, the current node is tested. If the attribute is found, its value is stored in the buffer pointed to by <i>val</i>. <i>len</i> should indicate the length of the buffer. If the attribute value is not needed, <i>val</i> can be set to NULL.</p>
<p>To avoid passing in an attribute value buffer that is not large enough to store the attribute value, <b>genders_getmaxvallen</b>(3) should be used to determine the minimum buffer size that should be used.</p>
<p><b>genders_testattrval()</b> tests if the node pointed to by <i>node</i> contains the attribute pointed to by <i>attr</i> and if that attribute is equal to the attribute value pointed to by <i>val</i>. If <i>val</i> is NULL, only the attribute is tested.</p> <h2>RETURN VALUES</h2>
<p>For <b>genders_testattr()</b>, if the node contains the attribute, 1 is returned. 0 is returned if the node does not contain the attribute.</p>
<p>For <b>genders_testattrval()</b>, if the node contains the attribute and it is equal to the attribute value, 1 is returned. 0 is returned if the node does not contain the attribute, or if the attribute is not equal to the attribute value.</p>
<p>For both <b>genders_testattr()</b> and <b>genders_testattrval()</b>, -1 is returned on error, and an error code is returned in <i>handle</i>. The error code can be retrieved via <b>genders_errnum</b>(3) , and a description of the error code can be retrieved via <b>genders_strerror</b>(3). Error codes are defined in genders.h.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>GENDERS_ERR_NULLHANDLE</b></dt> 
<dd>The <i>handle</i> parameter is NULL. The genders handle must be created with <b>genders_handle_create</b>(3).</dd> 
<dt><b>GENDERS_ERR_NOTLOADED</b></dt> 
<dd><b>genders_load_data</b>(3) has not been called to load genders data.</dd> 
<dt><b>GENDERS_ERR_OVERFLOW</b></dt> 
<dd>The buffer pointed to by <i>val</i> is not large enough to store the attribute value.</dd> 
<dt><b>GENDERS_ERR_PARAMETERS</b></dt> 
<dd>An incorrect parameter has been passed in.</dd> 
<dt><b>GENDERS_ERR_NOTFOUND</b></dt> 
<dd>The node pointed to by <i>node</i> cannot be found in the genders file or if <i>node</i>=NULL, the machine genders is running on is not listed in the genders database.</dd> 
<dt><b>GENDERS_ERR_MAGIC</b></dt> 
<dd><i>handle</i> has an incorrect magic number. <i>handle</i> does not point to a genders handle or <i>handle</i> has been destroyed by <b>genders_handle_destroy</b>(3).</dd>
</dl> <h2>FILES</h2>
<p>/usr/include/genders.h</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libgenders/">libgenders</a>(3), genders_handle_create(3), genders_load_data(3), genders_getmaxvallen(3), genders_errnum(3), genders_strerror(3)</p>
