---
title: "genders_nodelist_destroy(3)"
name: "genders_nodelist_destroy"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genders_nodelist_destroy/"
description: "genders_nodelist_destroy – list create, clear, and destroy routines"
---

<p>genders_nodelist_create, genders_nodelist_clear, genders_nodelist_destroy, genders_attrlist_create, genders_attrlist_clear, genders_attrlist_destroy, genders_vallist_create, genders_vallist_clear, genders_vallist_destroy - list create, clear, and destroy routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;genders.h&gt;
int genders_nodelist_create(genders_t handle, char ***nodelist);
int genders_nodelist_clear(genders_t handle, char **nodelist);
int genders_nodelist_destroy(genders_t handle, char **nodelist);
int genders_attrlist_create(genders_t handle, char ***attrlist);
int genders_attrlist_clear(genders_t handle, char **attrlist);
int genders_attrlist_destroy(genders_t handle, char **attrlist);
int genders_vallist_create(genders_t handle, char ***vallist);
int genders_vallist_clear(genders_t handle, char **vallist);
int genders_vallist_destroy(genders_t handle, char **vallist);</code></pre><h2>DESCRIPTION</h2>
<p><b>genders_nodelist_create()</b>, <b>genders_nodelist_clear()</b>, <b>genders_nodelist_destroy()</b>, <b>genders_attrlist_create()</b>, <b>genders_attrlist_clear()</b>, <b>genders_attrlist_destroy()</b>, <b>genders_vallist_create()</b>, <b>genders_vallist_clear()</b>, and <b>genders_vallist_destroy()</b> are used to create, clear, and destroy lists (arrays of strings) for use with <b>genders_getnodes</b>(3), <b>genders_getattr</b>(3), and <b>genders_getattr_all</b>(3).</p>
<p><b>genders_nodelist_create()</b>, <b>genders_attrlist_create()</b>, and <b>genders_vallist_create()</b> creates a list with minimum size to store nodes, attributes, and attribute values respectively. <i>nodelist</i>, <i>attrlist</i>, and <i>vallist</i> are respectively set to point to the created list. The created lists are guaranteed to store all the node, attribute, and value information returned from <b>genders_getnodes</b>(3), <b>genders_getattr</b>(3), and <b>genders_getattr_all</b>(3).</p>
<p><b>genders_nodelist_clear()</b>, <b>genders_attrlist_clear()</b>, and <b>genders_vallist_clear()</b> clear any information stored in the lists pointed to by <i>nodelist</i>, <i>attrlist</i>, and <i>vallist</i> repectively. They do not have be called after their respective create functions. They only have to be called after they are used in <b>genders_getnodes</b>(3), <b>genders_getattr</b>(3), and <b>genders_getattr_all</b>(3), and the programmer wishes to re-use the list.</p>
<p><b>genders_nodelist_destroy()</b>, <b>genders_attrlist_destroy()</b>, and <b>genders_vallist_destroy()</b> destroy the lists pointed to by <i>nodelist</i>, <i>attrlist</i>, and <i>vallist</i> respectively.</p>
<p>If no attributes or values are listed in the genders database all of the attrlist and vallist functions will do nothing. The pointer passed into <b>genders_attrlist_create()</b> and <b>genders_vallist_create()</b> will not be set.</p>
 <h2>RETURN VALUES</h2>
<p>On success, <b>genders_nodelist_create()</b>, <b>genders_attrlist_create()</b>, and <b>genders_vallist_create()</b> return the number of elements the created list can store. On success, <b>genders_nodelist_clear()</b>, <b>genders_attrlist_clear()</b>, <b>genders_vallist_clear()</b> <b>genders_nodelist_destroy()</b>, <b>genders_attrlist_destroy()</b>, <b>genders_vallist_destroy()</b> return 0. On error, -1 is returned, and an error code is returned in <i>handle</i>. The error code can be retrieved via <b>genders_errnum</b>(3) , and a description of the error code can be retrieved via <b>genders_strerror</b>(3). Error codes are defined in genders.h.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>GENDERS_ERR_NULLHANDLE</b></dt> 
<dd>The <i>handle</i> parameter is NULL. The genders handle must be created with <b>genders_handle_create</b>(3).</dd> 
<dt><b>GENDERS_ERR_NOTLOADED</b></dt> 
<dd><b>genders_load_data</b>(3) has not been called to load genders data. Before lists of appropriate size can be created, the genders file must be read and parsed.</dd> 
<dt><b>GENDERS_ERR_PARAMETERS</b></dt> 
<dd>An incorrect parameter has been passed in.</dd> 
<dt><b>GENDERS_ERR_NULLPTR</b></dt> 
<dd>A null pointer has been found in the list passed in.</dd> 
<dt><b>GENDERS_ERR_OUTMEM</b></dt> 
<dd><b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) has failed internally, system is out of memory.</dd> 
<dt><b>GENDERS_ERR_MAGIC</b></dt> 
<dd><i>handle</i> has an incorrect magic number. <i>handle</i> does not point to a genders handle or <i>handle</i> has been destroyed by <b>genders_handle_destroy</b>(3).</dd>
</dl> <h2>FILES</h2>
<p>/usr/include/genders.h</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libgenders/">libgenders</a>(3), genders_handle_create(3), genders_load_data(3), genders_getnodes(3), genders_getattr(3), genders_getattr_all(3), genders_errnum(3), genders_strerror(3)</p>
