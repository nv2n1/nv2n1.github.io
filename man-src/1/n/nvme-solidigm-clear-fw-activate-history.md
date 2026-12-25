---
title: "nvme-solidigm-clear-fw-activate-history(1)"
name: "nvme-solidigm-clear-fw-activate-history"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-solidigm-clear-fw-activate-history/"
description: "nvme-solidigm-clear-fw-activate-history – Clear firmware update history log"
---

<p>nvme-solidigm-clear-fw-activate-history – Clear firmware update history log</p> <h2>SYNOPSIS</h2>
<pre><code>nvme solidigm clear-fw-activate-history &lt;device&gt; [--no-uuid | -n]</code></pre><h2>DESCRIPTION</h2>
<p>This command is a redirect to the OCP plugin’s clear firmware update history log command. For detailed usage and options, please refer to the documentation for <i>nvme ocp clear-fw-activate-history</i>.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-n, --no-uuid</p>
<p>Do not try to automatically detect UUID index for this command (required for old OCP 1.0 support)</p> <h2>EXAMPLES</h2>
<p>•Clear the firmware update history log for the device:</p> <pre># nvme solidigm clear-fw-activate-history /dev/nvme0</pre> 
<p>•Clear the firmware update history log for an OCP 1.0 device:</p> <pre># nvme solidigm clear-fw-activate-history /dev/nvme0 --no-uuid</pre> <h2>SEE ALSO</h2>
<p>nvme-ocp-clear-fw-activate-history(1)</p> <h2>NVME</h2>
<p>Part of the nvme-cli suite.</p>
