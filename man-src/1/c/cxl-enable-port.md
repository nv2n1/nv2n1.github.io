---
title: "cxl-enable-port(1)"
name: "cxl-enable-port"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cxl-enable-port/"
description: "cxl-enable-port – activate / hot-add a given CXL port"
---

<p>cxl-enable-port – activate / hot-add a given CXL port</p> <h2>SYNOPSIS</h2>
<pre><code>cxl enable-port &lt;port0&gt; [&lt;port1&gt;..&lt;portN&gt;] [&lt;options&gt;]</code></pre><p>A port typically autoenables at initial device discovery. However, if it was manually disabled this command can trigger the kernel to activate it again. This involves detecting the state of the HDM (Host Managed Device Memory) Decoders and validating that CXL.mem is enabled for each port in the device’s hierarchy.</p><p>Given any enable or disable command, if the operation is a no-op due to the current state of a target (i.e. already enabled or disabled), it is still considered successful when executed even if no actual operation is performed. The target can be a bus, decoder, memdev, or region. The operation will still succeed, and report the number of bus/decoder/memdev/region operated on, even if the operation is a no-op.</p><h2>OPTIONS</h2>
<p>-e, --endpoint</p>
<p>Toggle from treating the port arguments as Switch Port identifiers to Endpoint Port identifiers.</p>
<p>-m, --enable-memdevs</p>
<p>Try to enable descendant memdevs after enabling the port. Recall that a memdev is only enabled after all CXL ports in its device topology ancestry are enabled.</p>
<p>--debug</p>
<p>Turn on additional debug messages including library debug.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>cxl-disable-port(1)</p>
