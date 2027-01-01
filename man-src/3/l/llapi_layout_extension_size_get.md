---
title: "llapi_layout_extension_size_get(3)"
name: "llapi_layout_extension_size_get"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_layout_extension_size_get/"
description: "llapi_layout_extension_size_get, llapi_layout_extension_size_set – get or set the extension size of an extension component of a Lustre file"
---

<p>llapi_layout_extension_size_get, llapi_layout_extension_size_set – get or set the extension size of an extension component of a Lustre file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_layout_extension_size_get(const struct llapi_layout *layout,
                                    uint64_t *ext_size);
int llapi_layout_extension_size_set(struct llapi_layout *layout,
                                    uint64_t ext_size);</code></pre><h2>DESCRIPTION</h2>
<p>The extension size is the unit of increase the previous component size when writing within the region of the current extension component. At the time of the change the OSTs of the previous component layout are checked if they have at least <i>ext_size</i> free space. In case there is not enough free space, the space covered by the extension component spills over to the next component (see examples in <b>lfs-setstripe</b>(1)).</p>
<p>In case of a random write to a middle of the extension component, the extension happens from the beginning of the extension component up to the current writing position plus the <i>ext_size</i>. However, the check for low space is still done for the <i>ext_size</i>.</p>
<p><b>llapi_layout_extension_size_get()</b> stores into <i>ext_size</i> the extension size of <i>layout</i>.</p>
<p><b>llapi_layout_extension_size_get()</b> sets the extension size of <i>layout</i> to <i>ext_size</i>.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_layout_extension_size_get()</b> and <b>llapi_layout_extension_size_set()</b> return 0 on success, or -1 if an error occurred (in which case, errno is set appropriately).</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_layout_extension_size_get()</b> and <b>llapi_layout_extension_size_set()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.13.0.</p> <h2>SEE ALSO</h2>
<p><b>lfs-setstripe</b>(1), <b>llapi_layout_alloc</b>(3), <b>llapi_layout_file_open</b>(3), <b>llapi_layout_stripe_size_get</b>(3), <b>llapi_layout_stripe_size_set</b>(3), <b>llapi_layout</b>(7), <b>lustreapi</b>(7)</p>
