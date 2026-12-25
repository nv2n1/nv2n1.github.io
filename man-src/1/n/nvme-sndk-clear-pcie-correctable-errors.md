---
title: "nvme-sndk-clear-pcie-correctable-errors(1)"
name: "nvme-sndk-clear-pcie-correctable-errors"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-clear-pcie-correctable-errors/"
description: "nvme-sndk-clear-pcie-correctable-errors – Clears the pcie correctable errors field returned in the smart-log-add command."
---

<p>nvme-sndk-clear-pcie-correctable-errors – Clears the pcie correctable errors field returned in the smart-log-add command.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk clear-pcie-correctable-errors &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends the sndk vendor unique clear pcie correctable errors command.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>This will only work on Sandisk devices supporting this feature. Results for any other device are undefined.</p> <h2>OPTIONS</h2>
<p>None</p> <h2>EXAMPLES</h2>
<p>•Clears the PCIe Correctable Error Count field returned in the smart-log-add command:</p> <pre># nvme sndk clear-pcie-correctable-errors /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
