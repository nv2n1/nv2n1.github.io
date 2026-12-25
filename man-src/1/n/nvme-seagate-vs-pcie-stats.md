---
title: "nvme-seagate-vs-pcie-stats(1)"
name: "nvme-seagate-vs-pcie-stats"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-seagate-vs-pcie-stats/"
description: "nvme-seagate-vs-pcie-stats – Retrieve Seagate vendor specific PCIe error statistics"
---

<p>nvme-seagate-vs-pcie-stats – Retrieve Seagate vendor specific PCIe error statistics</p> <h2>SYNOPSIS</h2>
<pre><code>nvme seagate vs-pcie-stats &lt;device&gt; [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This command will only work on Seagate devices supporting this feature. Not all commands work across all product families.</p>
<p>The <i>&lt;device&gt;</i> parameter is mandatory and it may be either an NVMe character device (ex: /dev/nvme0) or an nvme block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Output in binary format</p> <h2>EXAMPLES</h2>
<p>Get the vendor specific PCIe error statistics for the specified device.</p>
 <pre># nvme seagate vs-pcie-stats /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
