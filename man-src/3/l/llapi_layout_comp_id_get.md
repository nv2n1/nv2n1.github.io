---
title: "llapi_layout_comp_id_get(3)"
name: "llapi_layout_comp_id_get"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_layout_comp_id_get/"
description: "llapi_layout_comp_id_get – get the ID of a layout component."
---

<p>llapi_layout_comp_id_get – get the ID of a layout component.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_layout_comp_id_get(const struct llapi_layout *layout,
                             uint32_t *comp_id);</code></pre><h2>DESCRIPTION</h2>
<p>Return the unique numeric ID <i>comp_id</i> of the currently active component of <i>layout</i>. The ID of a component is a unique numeric identifier for the component within the layout of each file, and no age, ordering, relative position, or other semantics are implied by the component ID. If a file's layout is modified a large number of times, the component ID may be re-used but will always be unique within a single file's layout.</p> <h2>RETURN VALUES</h2>
<p>Return 0 on success. Return -1 if an error occurred and set errno appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_layout_comp_id_get()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.10.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_layout_alloc</b>(3), <b>llapi_layout_comp_use_id</b>(3), <b>llapi_layout_file_open</b>(3), <b>llapi_layout</b>(7), <b>lustreapi</b>(7)</p>
