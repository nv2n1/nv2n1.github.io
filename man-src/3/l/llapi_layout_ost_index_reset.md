---
title: "llapi_layout_ost_index_reset(3)"
name: "llapi_layout_ost_index_reset"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_layout_ost_index_reset/"
description: "llapi_layout_ost_index_reset – reset OST index of all Lustre file components"
---

<p>llapi_layout_ost_index_reset – reset OST index of all Lustre file components</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_layout_ost_index_reset(struct llapi_layout *layout);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_layout_ost_index_reset()</b> resets the starting ost_index number of all components in the specified file <i>layout</i> to <b>LLAPI_LAYOUT_DEFAULT</b>. This allows the MDS to automatically allocate the objects for each file component to the best OSTs available at that time.</p>
<p>This should be called when copying an existing file <i>layout</i> retrieved using one of <b>llapi_layout_get_by_fid</b>(3), <b>llapi_layout_get_by_fd</b>(3), <b>llapi_layout_get_by_path</b>(3), or <b>llapi_layout_get_by_xattr</b>(3), so that the OST selection is not copied exactly from the source layout if it is used with <b>llapi_layout_file_open</b>(3) to create a new file for migration, mirroring, or other replication task.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_layout_ost_index_reset()</b> returns 0 on success, or a negative error if an error occurred (in which case, errno is set appropriately).</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The layout does not have any valid components.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to complete operation.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_layout_ost_index_reset()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.7.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_layout_alloc</b>(3), <b>llapi_layout_file_open</b>(3), <b>llapi_layout_ost_index_set</b>(3), <b>llapi_layout</b>(7), <b>lustreapi</b>(7)</p>
