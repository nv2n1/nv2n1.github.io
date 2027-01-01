---
title: "llapi_layout_comp_flags_clear(3)"
name: "llapi_layout_comp_flags_clear"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_layout_comp_flags_clear/"
description: "llapi_layout_comp_flags_get, llapi_layout_comp_flags_set, llapi_layout_comp_flags_clear – get, set or clear the flags of a layout component."
---

<p>llapi_layout_comp_flags_get, llapi_layout_comp_flags_set, llapi_layout_comp_flags_clear – get, set or clear the flags of a layout component.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_layout_comp_flags_get(const struct llapi_layout *layout,
                                uint32_t *flags);
int llapi_layout_comp_flags_set(struct llapi_layout *layout,
                                uint32_t flags);
int llapi_layout_comp_flags_clear(struct llapi_layout *layout,
                                  uint32_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>Layout component flags are used to indicate the status of the component, only LCME_FL_INIT is supported now, which indicates the OST objects of the component have been initialized.</p>
<p><b>llapi_layout_comp_flags_get</b>(3) gets the flags of <i>layout</i> and stores it into <i>flags</i>.</p>
<p><b>llapi_layout_comp_flags_set</b>(3) sets the specified <i>flags</i> to the <i>layout</i>.</p>
<p><b>llapi_layout_comp_flags_clear</b>(3) clears the specified <i>flags</i> from the <i>layout</i>.</p> <h2>RETURN VALUES</h2>
<p>Return 0 on success, or -1 if an error occurred (in which case, errno is set appropriately).</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_layout_comp_flags_get(),</b> <b>llapi_layout_comp_flags_set()</b> and <b>llapi_layout_comp_flags_clear()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.10.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_layout_alloc</b>(3), <b>llapi_layout_file_open</b>(3), <b>llapi_layout</b>(7), <b>lustreapi</b>(7)</p>
