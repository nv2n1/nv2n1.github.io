---

title: "ndctl-disable-region(1)"
name: "ndctl-disable-region"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndctl-disable-region/"
description: "ndctl-disable-region – disable the given region(s) and all descendant namespaces"
---

<p>ndctl-disable-region – disable the given region(s) and all descendant namespaces</p> <h2>SYNOPSIS</h2>
<pre><code>ndctl disable-region &lt;region&gt; [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>A generic REGION device is registered for each PMEM range / interleave-set. LIBNVDIMM provides a built-in driver for these REGION devices. This driver is responsible for parsing namespace labels and instantiating PMEM namespaces for each coherent set of labels.</p> <h2>OPTIONS</h2>
<p>&lt;region&gt;</p>
<p>A <i>regionX</i> device name, or a region id number. Restrict the operation to the specified region(s). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --region option at all.</p>
<p>-b, --bus=</p>
<p>A bus id number, or a provider string (e.g. &quot;ACPI.NFIT&quot;). Restrict the operation to the specified bus(es). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --bus option at all.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ndctl-enable-region/">ndctl-enable-region</a>(1)</p>
