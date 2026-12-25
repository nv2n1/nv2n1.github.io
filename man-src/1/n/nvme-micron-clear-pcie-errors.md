---
title: "nvme-micron-clear-pcie-errors(1)"
name: "nvme-micron-clear-pcie-errors"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-micron-clear-pcie-errors/"
description: "nvme-micron-clear-pcie-errors – Clears correctable PCIe correctable errors of given Micron device"
---

<p>nvme-micron-clear-pcie-errors – Clears correctable PCIe correctable errors of given Micron device</p> <h2>SYNOPSIS</h2>
<pre><code>nvme micron clear-pcie-correctable-errors &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This command clears correctable pcie errors for the specified Micron device.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>This will only work on Micron devices devices of model numbers 54XX. Support for new devices may be added subsequently.</p> <h2>OPTIONS</h2>
<p>None</p> <h2>EXAMPLES</h2>
<p>•Retrieve NAND statistics information</p> <pre># nvme micron clear-pcie-correctable-errors /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
