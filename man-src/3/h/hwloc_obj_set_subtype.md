---
title: "hwloc_obj_set_subtype(3)"
name: "hwloc_obj_set_subtype"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_obj_set_subtype/"
description: "hwlocality_info_attr – Consulting and Adding Info Attributes"
---

<p>hwlocality_info_attr – Consulting and Adding Info Attributes</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>const char * hwloc_obj_get_info_by_name (hwloc_obj_t obj, const char *name)
int hwloc_obj_add_info (hwloc_obj_t obj, const char *name, const char *value)
int hwloc_obj_set_subtype (hwloc_topology_t topology, hwloc_obj_t obj, const char *subtype)</code></pre> <h2>Function Documentation</h2> <h3>int hwloc_obj_add_info (<b>hwloc_obj_t</b> obj, const char * name, const char * value)</h3>
<p>Add the given name and value pair to the given object info attributes. The info pair is appended to the existing info array even if another pair with the same name already exists.</p>

<p>The input strings are copied before being added in the object infos.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p><b>Note</b></p>
<p>This function may be used to enforce object colors in the lstopo graphical output by adding &quot;lstopoStyle&quot; as a name and &quot;Background=#rrggbb&quot; as a value. See CUSTOM COLORS in the <a href="/docs/linux/man/1-lstopo/">lstopo</a>(1) manpage for details.</p>
<p>If name or value contain some non-printable characters, they will be dropped when exporting to XML, see <b>hwloc_topology_export_xml()</b> in <b>hwloc/export.h</b>.</p> <h3>const char * hwloc_obj_get_info_by_name (<b>hwloc_obj_t</b> obj, const char * name) [inline]</h3>
<p>Search the given name in object infos and return the corresponding value. If multiple info attributes match the given name, only the first one is returned.</p>

<p><b>Returns</b></p>
<p>A pointer to the value string if it exists.</p>
<p>NULL if no such info attribute exists.</p> <p><b>Note</b></p>
<p>The string should not be freed by the caller, it belongs to the hwloc library.</p> <h3>int hwloc_obj_set_subtype (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_t</b> obj, const char * subtype)</h3>
<p>Set (or replace) the subtype of an object. The given subtype is copied internally, the caller is responsible for freeing the original subtype if needed.</p>

<p>If another subtype already exists in object, it is replaced. The given subtype may be NULL to remove the existing subtype.</p>

<p><b>Note</b></p>
<p>This function is mostly meant to initialize the subtype of user-added objects such as groups with <b>hwloc_topology_alloc_group_object()</b>.</p>
<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to ENOMEM on failure to allocate memory.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
