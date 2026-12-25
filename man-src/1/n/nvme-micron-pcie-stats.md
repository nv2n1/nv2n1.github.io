---
title: "nvme-micron-pcie-stats(1)"
name: "nvme-micron-pcie-stats"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-micron-pcie-stats/"
description: "nvme-micron-pcie-stats – Retrieves pcie error statistics for given micron device"
---

<p>nvme-micron-pcie-stats – Retrieves pcie error statistics for given micron device</p> <h2>SYNOPSIS</h2>
<pre><code>nvme micron vs-pcie-stats &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This command prints pcie correctable and uncorrectable error information for the given micron device.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>This will only work on Micron devices devices of model numbers 54XX. Support for new devices may be added subsequently.</p> <h2>OPTIONS</h2>
<p>None</p> <h2>EXAMPLES</h2>
<p>•Retrieve PCIe error information</p> <pre># nvme micron vs-pcie-stats /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
