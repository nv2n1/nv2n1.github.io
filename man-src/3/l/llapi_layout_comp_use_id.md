---
title: "llapi_layout_comp_use_id(3)"
name: "llapi_layout_comp_use_id"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_layout_comp_use_id/"
description: "llapi_layout_comp_use_id – set currently active component to given ID"
---

<p>llapi_layout_comp_use_id – set currently active component to given ID</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_layout_comp_use_id(struct llapi_layout *layout,
                             uint32_t *comp_id);</code></pre><h2>DESCRIPTION</h2>
<p>Sets currently active component of <i>layout</i> to the component with specified <i>comp_id</i>.</p> <h2>RETURN VALUES</h2>
<p>Return 0 on success. Otherwise, if an error occurred -1 is returned and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOENT</b></dt> 
<dd>No such component ID exists.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_layout_comp_use_id()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.10.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_layout_alloc</b>(3), <b>llapi_layout_comp_del</b>(3), <b>llapi_layout_comp_id_get</b>(3), <b>llapi_layout_comp_use</b>(3), <b>llapi_layout_file_open</b>(3), <b>llapi_layout</b>(7), <b>lustreapi</b>(7)</p>
