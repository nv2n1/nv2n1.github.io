---
title: "llapi_layout_comp_use(3)"
name: "llapi_layout_comp_use"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_layout_comp_use/"
description: "llapi_layout_comp_use – change current component to relative position"
---

<p>llapi_layout_comp_use – change current component to relative position</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_layout_comp_use(struct llapi_layout *layout,
                          enum llapi_layout_comp_use *pos);</code></pre><h2>DESCRIPTION</h2>
<p>Changes the currently active component of <i>layout</i> to the relative position given by <i>pos</i>. Possible values for <i>pos</i> are:</p>
<p><b>LLAPI_LAYOUT_COMP_USE_FIRST</b>: The first component of the layout.</p>
<p><b>LLAPI_LAYOUT_COMP_USE_LAST</b>: The last component of the layout.</p>
<p><b>LLAPI_LAYOUT_COMP_USE_NEXT</b>: The next component after the current one.</p>
<p><b>LLAPI_LAYOUT_COMP_USE_PREV</b>: The previous component before the current one.</p> <h2>RETURN VALUES</h2>
<p>Return 0 on success, and 1 when there is no next or previous component. Otherwise, if an error occurred -1 is returned and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>No such component ID exists.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_layout_comp_use()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.10.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_layout_alloc</b>(3), <b>llapi_layout_comp_del</b>(3), <b>llapi_layout_comp_use_id</b>(3), <b>llapi_layout_file_open</b>(3), <b>llapi_layout</b>(7), <b>lustreapi</b>(7)</p>
