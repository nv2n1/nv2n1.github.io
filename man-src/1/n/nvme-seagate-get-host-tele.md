---
title: "nvme-seagate-get-host-tele(1)"
name: "nvme-seagate-get-host-tele"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-seagate-get-host-tele/"
description: "nvme-seagate-get-host-tele – Retrieve Seagate Host-Initiated Telemetry in either hex-dump (default) or binary format"
---

<p>nvme-seagate-get-host-tele – Retrieve Seagate Host-Initiated Telemetry in either hex-dump (default) or binary format</p> <h2>SYNOPSIS</h2>
<pre><code>nvme seagate get-host-tele &lt;device&gt; [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This will only work on Seagate devices supporting this feature. Not all commands work across all product families.</p>
<p>The <i>&lt;device&gt;</i> parameter is mandatory and may be either an NVMe character device (ex: /dev/nvme0) or an block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-n &lt;NUM&gt;, --namespace-id=&lt;NUM&gt;</p>
<p>desired namespace</p>
<p>-i &lt;NUM&gt;, --log_specific=&lt;NUM&gt;</p>
<p>1 - controller shall capture Data representing the internal state of the controller at the time the command is processed. 0 - controller shall not update the Telemetry Host Initiated Data.</p>
<p>-b, --raw-binary</p>
<p>output in raw format</p> <h2>EXAMPLES</h2>
<p>Get the host initiated telemetry log in hexdump or binary format for the specified device.</p>
 <pre># nvme seagate get-host-tele /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
