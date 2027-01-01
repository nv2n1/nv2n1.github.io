---
title: "cxl-disable-port(1)"
name: "cxl-disable-port"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cxl-disable-port/"
description: "cxl-disable-port – disable / hot-remove a given CXL port and descendants"
---

<p>cxl-disable-port – disable / hot-remove a given CXL port and descendants</p> <h2>SYNOPSIS</h2>
<pre><code>cxl disable-port &lt;port0&gt; [&lt;port1&gt;..&lt;portN&gt;] [&lt;options&gt;]</code></pre><p>For test and debug scenarios, disable a CXL port and any memory devices dependent on this port being active for CXL.mem operation.</p><p>Given any enable or disable command, if the operation is a no-op due to the current state of a target (i.e. already enabled or disabled), it is still considered successful when executed even if no actual operation is performed. The target can be a bus, decoder, memdev, or region. The operation will still succeed, and report the number of bus/decoder/memdev/region operated on, even if the operation is a no-op.</p><h2>OPTIONS</h2>
<p>-e, --endpoint</p>
<p>Toggle from treating the port arguments as Switch Port identifiers to Endpoint Port identifiers.</p>
<p>-f, --force</p>
<p>DANGEROUS: Override the safety measure that blocks attempts to disable a port if the tool determines a descendent memdev is in active usage. Recall that CXL memory ranges might have been established by platform firmware and disabling an active device is akin to force removing memory from a running system.</p>
<p>--debug</p>
<p>Turn on additional debug messages including library debug.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>cxl-disable-port(1)</p>
