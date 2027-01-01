---
title: "cxl-disable-memdev(1)"
name: "cxl-disable-memdev"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cxl-disable-memdev/"
description: "cxl-disable-memdev – deactivate / hot-remove a given CXL memdev"
---

<p>cxl-disable-memdev – deactivate / hot-remove a given CXL memdev</p> <h2>SYNOPSIS</h2>
<pre><code>cxl disable-memdev &lt;mem0&gt; [&lt;mem1&gt;..&lt;memN&gt;] [&lt;options&gt;]</code></pre><p>Given any enable or disable command, if the operation is a no-op due to the current state of a target (i.e. already enabled or disabled), it is still considered successful when executed even if no actual operation is performed. The target can be a bus, decoder, memdev, or region. The operation will still succeed, and report the number of bus/decoder/memdev/region operated on, even if the operation is a no-op.</p><h2>OPTIONS</h2>
<p>&lt;memory device(s)&gt;</p>
<p>A <i>memX</i> device name, or a memdev id number. Restrict the operation to the specified memdev(s). The keyword <i>all</i> can be specified to indicate the lack of any restriction.</p>
<p>-S, --serial</p>
<p>Rather an a memdev id number, interpret the &lt;memdev&gt; argument(s) as a list of serial numbers.</p>
<p>-b, --bus=</p>
<p>Restrict the operation to the specified bus.</p>
<p>-f, --force</p>
<p>DANGEROUS: Override the safety measure that blocks attempts to disable a device if the tool determines the memdev is in active usage. Recall that CXL memory ranges might have been established by platform firmware and disabling an active device is akin to force removing memory from a running system. Going down this path does not offline active memory if they are currently online. User is recommended to offline and disable the appropriate regions before disabling the memdevs.</p>
<p>-v</p>
<p>Turn on verbose debug messages in the library (if libcxl was built with logging and debug enabled).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>cxl-enable-memdev(1)</p>
