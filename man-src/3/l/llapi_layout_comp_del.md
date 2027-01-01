---
title: "llapi_layout_comp_del(3)"
name: "llapi_layout_comp_del"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_layout_comp_del/"
description: "llapi_layout_comp_add, llapi_layout_comp_del – add or delete a layout component into/from the layout."
---

<p>llapi_layout_comp_add, llapi_layout_comp_del – add or delete a layout component into/from the layout.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_layout_comp_add(struct llapi_layout *layout,
                          struct llapi_layout *comp);
int llapi_layout_comp_del(struct llapi_layout *layout,
                          struct llapi_layout *comp);</code></pre><h2>DESCRIPTION</h2>
<p>A composite layout is made of several layout components.</p>
<p><b>llapi_layout_comp_add</b>(3) adds the layout component <i>comp</i> into the existing in-memory <i>layout</i> under construction, and <i>comp</i> is freed. The <i>layout</i> will be turned into composite if it was plain before adding. All layout attributes of <i>comp</i> will be inherited from the <i>layout</i>, unless otherwise specified for this component by llapi_layout_*_set(3) functions.</p>
<p><b>llapi_layout_comp_del</b>(3) deletes the layout component <i>comp</i> from the in-memory <i>layout</i>, but does not delete the component from an existing file layout on the MDT.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_layout_comp_add()</b> and <b>llapi_layout_comp_del()</b> return 0 on success, or -1 if an error occurred (in which case, <b>errno</b> is set appropriately).</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_layout_comp_add()</b> and <b>llapi_layout_comp_del()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.10.0.</p> <h2>SEE ALSO</h2>
<p><b>llapi_layout_alloc</b>(3), <b>llapi_layout_file_comp_add</b>(3), <b>llapi_layout_file_comp_del</b>(3), <b>llapi_layout_file_open</b>(3), <b>llapi_layout_free</b>(3), <b>llapi_layout</b>(7), <b>lustreapi</b>(7)</p>
