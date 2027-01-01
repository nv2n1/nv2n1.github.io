---
title: "llapi_layout_file_comp_add(3)"
name: "llapi_layout_file_comp_add"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_layout_file_comp_add/"
description: "llapi_layout_file_comp_add – add one or more components into an existing file."
---

<p>llapi_layout_file_comp_add – add one or more components into an existing file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_layout_file_comp_add(const char *path,
                               const struct llapi_layout *layout);</code></pre><h2>DESCRIPTION</h2>
<p>Add component(s) specified in <i>layout</i> into the existing file <i>path</i>.</p> <h2>RETURN VALUES</h2>
<p>Return 0 on success, or -1 if an error occurred (in which case, errno is set appropriately).</p> <h2>ERRORS</h2>
<dl> 
<dt><small>EINVAL</small></dt> 
<dd>An invalid argument was specified.</dd> 
<dt><b>ENOENT</b></dt> 
<dd><i>path</i> doesn't exist.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_layout_file_comp_add()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.10.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_layout_alloc</b>(3), <b>llapi_layout_comp_add</b>(3), <b>llapi_layout_comp_del</b>(3), <b>llapi_layout_file_open</b>(3), <b>llapi_layout</b>(7), <b>lustreapi</b>(7)</p>
