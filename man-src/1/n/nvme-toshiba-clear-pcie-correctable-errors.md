---
title: "nvme-toshiba-clear-pcie-correctable-errors(1)"
name: "nvme-toshiba-clear-pcie-correctable-errors"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-toshiba-clear-pcie-correctable-errors/"
description: "nvme-toshiba-clear-pcie-correctable-errors – Reset the PCIe correctable errors count to zero."
---

<p>nvme-toshiba-clear-pcie-correctable-errors – Reset the PCIe correctable errors count to zero.</p> <h2>SYNOPSIS</h2>
<pre><code>'nvme toshiba clear-pcie-correctable-errors ' &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends the Toshiba clear PCIe correctable errors request.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p> <h2>EXAMPLES</h2>
<p>•Clear the PCIe correctable errors count:</p> <pre># nvme toshiba clear-pcie-correctable-errors /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
