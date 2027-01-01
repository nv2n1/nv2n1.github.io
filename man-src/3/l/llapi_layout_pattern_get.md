---
title: "llapi_layout_pattern_get(3)"
name: "llapi_layout_pattern_get"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_layout_pattern_get/"
description: "llapi_layout_pattern_get, llapi_layout_pattern_set – get or set the RAID striping pattern of a Lustre file"
---

<p>llapi_layout_pattern_get, llapi_layout_pattern_set – get or set the RAID striping pattern of a Lustre file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_layout_pattern_get(const struct llapi_layout *layout,
                             uint64_t *pattern);
int llapi_layout_pattern_set(struct llapi_layout *layout,
                             uint64_t pattern);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_layout_pattern_get()</b> stores into <i>pattern</i> the RAID striping pattern used by layout <i>layout</i>.</p>
<p><b>llapi_layout_pattern_set()</b> sets the RAID striping pattern of <i>layout</i> to <i>pattern</i>. Currently the only supported RAID pattern is RAID0. If <i>pattern</i> is not a supported RAID pattern the return value will be -1 and errno will be set to <b>EOPNOTSUPP</b>.</p>
<p>A <i>pattern</i> value of <b>LLAPI_LAYOUT_DEFAULT</b> means that the filesystem default RAID pattern will be used.</p>
<p>A <i>pattern</i> value of <b>LLAPI_LAYOUT_RAID0</b> means that the RAID0 pattern will be used.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_layout_pattern_get()</b> and <b>llapi_layout_pattern_set()</b> return 0 on success, or -1 if an error occurred (in which case, errno is set appropriately).</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>An unsupported RAID pattern was specified.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_layout_pattern_get()</b> and <b>llapi_layout_pattern_set()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.7.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_layout_alloc</b>(3), <b>llapi_layout_file_open</b>(3), <b>llapi_layout</b>(7), <b>lustreapi</b>(7)</p>
