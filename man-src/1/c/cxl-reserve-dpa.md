---
title: "cxl-reserve-dpa(1)"
name: "cxl-reserve-dpa"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cxl-reserve-dpa/"
description: "cxl-reserve-dpa – allocate device-physical address space"
---

<p>cxl-reserve-dpa – allocate device-physical address space</p> <h2>SYNOPSIS</h2>
<pre><code>cxl reserve-dpa &lt;mem0&gt; [&lt;mem1&gt;..&lt;memN&gt;] [&lt;options&gt;]</code></pre><p>The CXL region provisioning process proceeds in multiple steps. One of the steps is identifying and reserving the DPA span that each member of the interleave-set (region) contributes in advance of attaching that allocation to a region. For development, test, and debug purposes this command is a helper to find the next available decoder on endpoint (memdev) and mark a span of DPA as busy.</p><h2>OPTIONS</h2>
<p>&lt;memory device(s)&gt;</p>
<p>A <i>memX</i> device name, or a memdev id number. Restrict the operation to the specified memdev(s). The keyword <i>all</i> can be specified to indicate the lack of any restriction.</p>
<p>-S, --serial</p>
<p>Rather an a memdev id number, interpret the &lt;memdev&gt; argument(s) as a list of serial numbers.</p>
<p>-b, --bus=</p>
<p>Restrict the operation to the specified bus.</p>
<p>-d, --decoder</p>
<p>Specify the decoder to attempt the allocation. The CXL specification mandates that allocations must be ordered by DPA and decoder instance. I.e. the lowest DPA allocation on the device is covered by decoder0, and the last / highest DPA allocation is covered by the last decoder. This ordering is enforced by the kernel. By default the tool picks the <i>next</i> <i>available</i> decoder.</p>
<p>-t, --type</p>
<p>Select the partition for the allocation. CXL devices implement a partition that divdes <i>ram</i> and <i>pmem</i> capacity, where <i>pmem</i> capacity consumes the higher DPA capacity above the partition boundary. The type defaults to <i>pmem</i>. Note that given CXL DPA allocation constraints, once any <i>pmem</i> allocation is established then all remaining <i>ram</i> capacity becomes reserved (skipped).</p>
<p>-f, --force</p>
<p>The kernel enforces CXL DPA allocation ordering constraints, and the tool anticipates those and fails operations that are expected to fail without sending them to the kernel. For test purposes, continue to attempt &quot;expected to fail&quot; operations to exercise the driver.</p>
<p>-s, --size</p>
<p>Specify the size of the allocation. This option supports the suffixes &quot;k&quot; or &quot;K&quot; for KiB, &quot;m&quot; or &quot;M&quot; for MiB, &quot;g&quot; or &quot;G&quot; for GiB and &quot;t&quot; or &quot;T&quot; for TiB. This defaults to &quot;all available capacity of the specified type&quot;.</p>
<p>-v</p>
<p>Turn on verbose debug messages in the library (if libcxl was built with logging and debug enabled).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>cxl-free-dpa(1)</p>
