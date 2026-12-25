---
title: "nvme-solidigm-clear-pcie-correctable-errors(1)"
name: "nvme-solidigm-clear-pcie-correctable-errors"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-solidigm-clear-pcie-correctable-errors/"
description: "nvme-solidigm-clear-pcie-correctable-errors – Clear PCIe Correctable Error Counters"
---

<p>nvme-solidigm-clear-pcie-correctable-errors – Clear PCIe Correctable Error Counters</p> <h2>SYNOPSIS</h2>
<pre><code>nvme solidigm clear-pcie-correctable-errors &lt;device&gt; [--no-uuid | -n]</code></pre><h2>DESCRIPTION</h2>
<p>This command is a redirect to the OCP plugin’s clear PCIe correctable error counters command. For detailed usage and options, please refer to the documentation for <i>nvme ocp clear-pcie-correctable-error-counters</i>.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-n, --no-uuid</p>
<p>Do not try to automatically detect UUID index for this command (required for old OCP 1.0 support). This option is necessary for devices that do not support OCP 2.0 or NVMe 1.4.</p> <h2>EXAMPLES</h2>
<p>•Clear PCIe Correctable Error Counters for the device:</p> <pre># nvme solidigm clear-pcie-correctable-errors /dev/nvme0</pre> 
<p>•Clear PCIe Correctable Error Counters for an OCP 1.0 device:</p> <pre># nvme solidigm clear-pcie-correctable-errors /dev/nvme0 --no-uuid</pre> <h2>SEE ALSO</h2>
<p>nvme-ocp-clear-pcie-correctable-error-counters(1)</p> <h2>NVME</h2>
<p>Part of the nvme-cli suite.</p>
