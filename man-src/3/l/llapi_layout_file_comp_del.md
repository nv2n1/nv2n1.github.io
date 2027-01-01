---
title: "llapi_layout_file_comp_del(3)"
name: "llapi_layout_file_comp_del"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_layout_file_comp_del/"
description: "llapi_layout_file_comp_del – delete the specified layout component from an existing file."
---

<p>llapi_layout_file_comp_del – delete the specified layout component from an existing file.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_layout_file_comp_del(const char *path,
                               uint32_t id, uint32_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>Deletes the layout component(s) specified by <i>id</i> or <i>flags</i> from an existing file. The <i>id</i> must be a real unique component ID, when <i>flags</i> is specified, <i>id</i> must be set to zero. Available <i>flags</i> are:</p>
<p><b>LCME_FL_INIT:</b> Instantiated components in the layout.</p>
<p><b>LCME_FL_NEG|LCME_FL_INIT:</b> Uninstantiated components in the layout.</p> <h2>RETURN VALUES</h2>
<p>Returns 0 on success, or -1 if an error occurred (in which case, errno is set appropriately).</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd> 
<dt><b>ENOENT</b></dt> 
<dd><i>path</i> doesn't exist or the specified component isn't found in file.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_layout_file_comp_del()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.10.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_layout_alloc</b>(3), <b>llapi_layout_comp_id_get</b>(3), <b>llapi_layout_comp_use_id</b>(3), <b>llapi_layout_file_comp_add</b>(3), <b>llapi_layout_file_open</b>(3), <b>llapi_layout_get_by_path</b>(3), <b>llapi_layout</b>(7), <b>lustreapi</b>(7)</p>
