---
title: "llapi_layout_comp_extent_get(3)"
name: "llapi_layout_comp_extent_get"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_layout_comp_extent_get/"
description: "llapi_layout_comp_extent_get, llapi_layout_comp_extent_set – get or set the extent of a layout component."
---

<p>llapi_layout_comp_extent_get, llapi_layout_comp_extent_set – get or set the extent of a layout component.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_layout_comp_extent_get(const struct llapi_layout *layout,
                                 uint64_t *start, uint64_t *end);
int llapi_layout_comp_extent_set(const struct llapi_layout *layout,
                                 uint64_t start, uint64_t end);</code></pre><h2>DESCRIPTION</h2>
<p>The extent [start, end) defines the range of a layout component.</p>
<p><b>llapi_layout_comp_extent_get</b>(3) gets the extent of the current component of <i>layout</i> and stores it into <i>start</i> and <i>end</i>.</p>
<p><b>llapi_layout_comp_extent_set</b>(3) sets the extent [<i>start</i>, <i>end</i>) to the current component of <i>layout</i>.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_layout_comp_extent_get()</b> and <b>llapi_layout_comp_extent_set()</b> return 0 on success, or -1 if an error occurred (in which case, errno is set appropriately).</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_layout_comp_extent_get()</b> and <b>llapi_layout_comp_extent_set()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.10.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_layout_alloc</b>(3), <b>llapi_layout_file_open</b>(3), <b>llapi_layout</b>(7), <b>lustreapi</b>(7)</p>
