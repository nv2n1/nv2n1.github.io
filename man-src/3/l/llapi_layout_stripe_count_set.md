---
title: "llapi_layout_stripe_count_set(3)"
name: "llapi_layout_stripe_count_set"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_layout_stripe_count_set/"
description: "llapi_layout_stripe_count_get, llapi_layout_stripe_count_set – get or set the stripe count of a Lustre file"
---

<p>llapi_layout_stripe_count_get, llapi_layout_stripe_count_set – get or set the stripe count of a Lustre file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_layout_stripe_count_get(const struct llapi_layout *layout,
                                  uint64_t *stripe_count);
int llapi_layout_stripe_count_set(struct llapi_layout *layout,
                                  uint64_t stripe_count);</code></pre><h2>DESCRIPTION</h2>
<p>The stripe count of a Lustre file defines the number of OSTs used to store the file.</p>
<p><b>llapi_layout_stripe_count_get()</b> stores into <i>stripe_count</i> the stripe count of <i>layout</i>.</p>
<p><b>llapi_layout_stripe_count_set()</b> sets the stripe count of <i>layout</i> to <i>stripe_count</i>.</p>
<p>A <i>stripe_count</i> value of <b>LLAPI_LAYOUT_DEFAULT</b> means that the default stripe count will be used.</p>
<p>A <i>stripe_count</i> value of <b>LLAPI_LAYOUT_WIDE</b> means that the file will be striped as widely as possible.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_layout_stripe_count_get()</b> and <b>llapi_layout_stripe_count_set()</b> return 0 on success, or -1 if an error occurred (in which case, errno is set appropriately).</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_layout_stripe_count_get()</b> and <b>llapi_layout_stripe_count_set()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.7.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_layout_alloc</b>(3), <b>llapi_layout_file_open</b>(3), <b>llapi_layout</b>(7), <b>lustreapi</b>(7)</p>
