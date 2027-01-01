---
title: "llapi_layout_ost_index_set(3)"
name: "llapi_layout_ost_index_set"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_layout_ost_index_set/"
description: "llapi_layout_ost_index_get, llapi_layout_ost_index_set – get or set the OST index of a stripe of a Lustre file"
---

<p>llapi_layout_ost_index_get, llapi_layout_ost_index_set – get or set the OST index of a stripe of a Lustre file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_layout_ost_index_get(const struct llapi_layout *layout,
                               int stripe_number, uint64_t *ost_index);
int llapi_layout_ost_index_set(struct llapi_layout *layout,
                               int stripe_number, uint64_t ost_index);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_layout_ost_index_get()</b> stores into <i>ost_index</i> the index number of the Lustre OST associated with <i>stripe_number</i> in <i>layout</i>.</p>
<p><b>llapi_layout_ost_index_set()</b> sets the OST index of <i>stripe_number</i> in <i>layout</i> to <i>ost_index</i>. This allows an application to control which OSTs will be used to allocate storage for a file. Setting the starting OST index for a file (<i>stripe_number</i>=0) is supported with all versions of Lustre, and other stripes in the file will be assigned sequentially by the filesystem. Setting the OST indices other than stripe 0 is only supported with Lustre 2.7 and later, and will return an error at file creation time for 2.6 and earlier.</p>
<p>It is an error to call <b>llapi_layout_ost_index_get()</b> with a <i>layout</i> that was not initialized with one of <b>llapi_layout_get_by_fd()</b>, <b>llapi_layout_get_by_fid()</b>, or <b>llapi_layout_get_by_path()</b>.</p>
<p>An <i>ost_index</i> value of <b>LLAPI_LAYOUT_DEFAULT</b> is only valid for <i>stripe_number</i>=0 and means that an OST index will be automatically assigned by the filesystem and will reset previously-set <i>stripe_number</i> assignments.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_layout_ost_index_get()</b> and <b>llapi_layout_ost_index_set()</b> return 0 on success, or -1 if an error occurred (in which case, errno is set appropriately).</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>Attempted to set index of a stripe other than stripe 0.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_layout_ost_index_get()</b> and <b>llapi_layout_ost_index_set()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.7.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_layout_alloc</b>(3), <b>llapi_layout_file_open</b>(3), <b>llapi_layout</b>(7), <b>lustreapi</b>(7)</p>
