---
title: "ndctl-disable-dimm(1)"
name: "ndctl-disable-dimm"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndctl-disable-dimm/"
description: "ndctl-disable-dimm – disable one or more idle dimms"
---

<p>ndctl-disable-dimm – disable one or more idle dimms</p> <h2>SYNOPSIS</h2>
<pre><code>ndctl disable-dimm &lt;dimm&gt; [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>A generic DIMM device object, named /dev/nmemX, is registered for each memory device indicated in the ACPI NFIT table, or other platform NVDIMM resource discovery mechanism. The LIBNVDIMM core provides a built-in driver for these DIMM devices. The driver is responsible for determining if the DIMM implements a namespace label area, and initializing the kernel’s in-memory copy of that label data.</p>
<p>The kernel performs runtime modifications of that data when namespace provisioning actions are taken, and actively blocks userspace from initiating label data changes while the DIMM is active in any region. Disabling a DIMM, after all the regions it is a member of have been disabled, allows userspace to manually update the label data to be consumed when the DIMM is next enabled.</p> <h2>OPTIONS</h2>
<p>&lt;dimm&gt;</p>
<p>A <i>nmemX</i> device name, or a dimm id number. Restrict the operation to the specified dimm(s). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --dimm option at all.</p>
<p>-b, --bus=</p>
<p>A bus id number, or a provider string (e.g. &quot;ACPI.NFIT&quot;). Restrict the operation to the specified bus(es). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --bus option at all.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>ndctl-enable-dimm(1)</p>
