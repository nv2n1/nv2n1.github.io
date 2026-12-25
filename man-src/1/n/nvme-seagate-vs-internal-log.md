---
title: "nvme-seagate-vs-internal-log(1)"
name: "nvme-seagate-vs-internal-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-seagate-vs-internal-log/"
description: "nvme-seagate-vs-internal-log – Retrieve Seagate vendor specific Controller-Initiated Telemetry in binary"
---

<p>nvme-seagate-vs-internal-log – Retrieve Seagate vendor specific Controller-Initiated Telemetry in binary</p> <h2>SYNOPSIS</h2>
<pre><code>nvme seagate vs-internal-log &lt;device&gt; [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This command will only work on Seagate devices supporting this feature. Not all commands work across all product families.</p>
<p>The <i>&lt;device&gt;</i> parameter is mandatory and may be either an NVMe character device (ex: /dev/nvme0) or an nvme block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-n &lt;NUM&gt;, --namespace-id=&lt;NUM&gt;</p>
<p>Desired namespace</p>
<p>-f &lt;FILE&gt;, --dump-file=&lt;FILE&gt;</p>
<p>Dump file</p> <h2>EXAMPLES</h2>
<p>Get the Seagate vendor specific Controller-Initiated telemetry log for the specified device.</p>
 <pre># nvme seagate vs-internal-log /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
