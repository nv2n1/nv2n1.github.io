---
title: "nvme-ocp-clear-pcie-correctable-error-counters(1)"
name: "nvme-ocp-clear-pcie-correctable-error-counters"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-ocp-clear-pcie-correctable-error-counters/"
description: "nvme-ocp-clear-pcie-correctable-error-counters – Clear PCIe correctable error counters"
---

<p>nvme-ocp-clear-pcie-correctable-error-counters – Clear PCIe correctable error counters</p> <h2>SYNOPSIS</h2>
<pre><code>nvme ocp clear-pcie-correctable-error-counters &lt;device&gt; [--no-uuid | -n]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, Clear PCIe correctable error counters.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or block device (ex: /dev/nvme0n1).</p>
<p>This command with no option added, will try to automatically detect the parameters of the command. This will work successfully or fail gracefully for devices supporting UUID for Vendor Specific Information (NVMe 1.4 or later, OCP 2.0 requires NVMe 1.4b). For devices that do not support OCP 2.0 the command will fail gracefully, unless the --no-uuid option is provided.</p>
<p>For OCP 1.0 devices (before NVMe 1.4) the --no-uuid option is required. When --no-uuid option is provided, results for devices before NVMe 1.4 without OCP support are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-n, --no-uuid</p>
<p>Do not try to automatically detect UUID index for this command (required for old OCP 1.0 support)</p> <h2>EXAMPLES</h2>
<p>•Clears PCIe correctable error counters Log for the device:</p> <pre># nvme ocp clear-pcie-correctable-error-counters /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
