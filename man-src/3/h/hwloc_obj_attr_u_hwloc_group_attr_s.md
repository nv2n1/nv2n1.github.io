---

title: "hwloc_obj_attr_u_hwloc_group_attr_s(3)"
name: "hwloc_obj_attr_u_hwloc_group_attr_s"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_obj_attr_u_hwloc_group_attr_s/"
description: "hwloc_obj_attr_u::hwloc_group_attr_s"
---

<p>hwloc_obj_attr_u::hwloc_group_attr_s</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hwloc.h&gt;</code></pre><h3>Data Fields</h3><p>unsigned depth unsigned kind unsigned subkind unsigned char dont_merge</p><h2>Detailed Description</h2>
<p>Group-specific Object Attributes.</p> <h2>Field Documentation</h2> <h3>unsigned hwloc_obj_attr_u::hwloc_group_attr_s::depth</h3>
<p>Depth of group object. It may change if intermediate Group objects are added.</p> <h3>unsigned char hwloc_obj_attr_u::hwloc_group_attr_s::dont_merge</h3>
<p>Flag preventing groups from being automatically merged with identical parent or children.</p> <h3>unsigned hwloc_obj_attr_u::hwloc_group_attr_s::kind</h3>
<p>Internally-used kind of group.</p> <h3>unsigned hwloc_obj_attr_u::hwloc_group_attr_s::subkind</h3>
<p>Internally-used subkind to distinguish different levels of groups with same kind.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
