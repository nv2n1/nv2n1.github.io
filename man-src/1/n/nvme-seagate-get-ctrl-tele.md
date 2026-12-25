---
title: "nvme-seagate-get-ctrl-tele(1)"
name: "nvme-seagate-get-ctrl-tele"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-seagate-get-ctrl-tele/"
description: "nvme-seagate-get-ctrl-tele – Retrieve Seagate Controller-Initiated Telemetry in either hex-dump (default) or binary format"
---

<p>nvme-seagate-get-ctrl-tele – Retrieve Seagate Controller-Initiated Telemetry in either hex-dump (default) or binary format</p> <h2>SYNOPSIS</h2>
<pre><code>nvme seagate get-ctrl-tele &lt;device&gt; [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This command will only work on Seagate devices supporting this feature. Not all commands work across all product families.</p>
<p>The '&lt;device&gt;'parameter is mandatory and may be either an NVMe character device (ex: /dev/nvme0) or an nvme block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-n &lt;NUM&gt;, --namespace-id=&lt;NUM&gt;</p>
<p>Desired namespace</p>
<p>-b, --raw-binary</p>
<p>Output in raw format</p> <h2>EXAMPLES</h2>
<p>Get the controller initiated telemetry log in hexdump or binary format for the specified device.</p>
 <pre># nvme seagate get-ctrl-tele /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
