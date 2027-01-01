---
title: "cxl-free-dpa(1)"
name: "cxl-free-dpa"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cxl-free-dpa/"
description: "cxl-free-dpa – release device-physical address space"
---

<p>cxl-free-dpa – release device-physical address space</p> <h2>SYNOPSIS</h2>
<pre><code>cxl free-dpa &lt;mem0&gt; [&lt;mem1&gt;..&lt;memN&gt;] [&lt;options&gt;]</code></pre><p>The CXL region provisioning process proceeds in multiple steps. One of the steps is identifying and reserving the DPA span that each member of the interleave-set (region) contributes in advance of attaching that allocation to a region. For development, test, and debug purposes this command is a helper to find the last allocated decoder on a device and zero-out / free its DPA allocation.</p><h2>OPTIONS</h2>
<p>&lt;memory device(s)&gt;</p>
<p>A <i>memX</i> device name, or a memdev id number. Restrict the operation to the specified memdev(s). The keyword <i>all</i> can be specified to indicate the lack of any restriction.</p>
<p>-S, --serial</p>
<p>Rather an a memdev id number, interpret the &lt;memdev&gt; argument(s) as a list of serial numbers.</p>
<p>-b, --bus=</p>
<p>Restrict the operation to the specified bus.</p>
<p>-d, --decoder</p>
<p>Specify the decoder to free. The CXL specification mandates that DPA must be released in the reverse order it was allocated. See cxl-reserve-dpa(1)</p>
<p>-t, --type</p>
<p>Constrain the search for &quot;last allocated decoder&quot; to decoders targeting the given partition.</p>
<p>-f, --force</p>
<p>The kernel enforces CXL DPA ordering constraints on deallocation events, and the tool anticipates those and fails operations that are expected to fail without sending them to the kernel. For test purposes, continue to attempt &quot;expected to fail&quot; operations to exercise the driver.</p>
<p>-v</p>
<p>Turn on verbose debug messages in the library (if libcxl was built with logging and debug enabled).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>cxl-reserve-dpa(1)</p>
