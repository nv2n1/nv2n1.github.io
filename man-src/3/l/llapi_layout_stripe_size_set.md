---
title: "llapi_layout_stripe_size_set(3)"
name: "llapi_layout_stripe_size_set"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_layout_stripe_size_set/"
description: "llapi_layout_stripe_size_get, llapi_layout_stripe_size_set – get or set the stripe size of a Lustre file"
---

<p>llapi_layout_stripe_size_get, llapi_layout_stripe_size_set – get or set the stripe size of a Lustre file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_layout_stripe_size_get(const struct llapi_layout *layout,
                                 uint64_t *stripe_size);
int llapi_layout_stripe_size_set(struct llapi_layout *layout,
                                 uint64_t stripe_size);</code></pre><h2>DESCRIPTION</h2>
<p>The stripe size indicates how much data to write to one OST before moving to the next OST.</p>
<p><b>llapi_layout_stripe_size_get()</b> stores into <i>stripe_size</i> the stripe size of <i>layout</i>.</p>
<p><b>llapi_layout_stripe_size_set()</b> sets the stripe size of <i>layout</i> to <i>stripe_size</i>.</p>
<p>A <i>stripe_size</i> value of <b>LLAPI_LAYOUT_DEFAULT</b> means that the default stripe size will be used.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_layout_stripe_size_get()</b> and <b>llapi_layout_stripe_size_set()</b> return 0 on success, or -1 if an error occurred (in which case, errno is set appropriately).</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_layout_stripe_size_get()</b> and <b>llapi_layout_stripe_size_set()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.7.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_layout_alloc</b>(3), <b>llapi_layout_extension_size_get</b>(3), <b>llapi_layout_extension_size_set</b>(3), <b>llapi_layout_file_open</b>(3), <b>llapi_layout</b>(7), <b>lustreapi</b>(7)</p>
