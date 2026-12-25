---
title: "nvme-seagate-clear-pcie-correctable-errors(1)"
name: "nvme-seagate-clear-pcie-correctable-errors"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-seagate-clear-pcie-correctable-errors/"
description: "nvme-seagate-clear-pcie-correctable-errors – Clear Seagate PCIe error statistics"
---

<p>nvme-seagate-clear-pcie-correctable-errors – Clear Seagate PCIe error statistics</p> <h2>SYNOPSIS</h2>
<pre><code>nvme seagate clear-pcie-correctable-errors [&lt;device&gt;] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This command will only work on Seagate devices supporting this feature. Not all commands work across all product families.</p>
<p>The <i>&lt;device&gt;</i> parameter is mandatory and may be either an NVMe character device (ex: /dev/nvme0), or an nvme block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-s, --save</p>
<p>Specifies that the controller shall save the attribute</p> <h2>EXAMPLES</h2>
<p>Clears the PCIe error statistics from the device.</p>
 <pre># nvme seagate clear-pcie-correctable-errors /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
