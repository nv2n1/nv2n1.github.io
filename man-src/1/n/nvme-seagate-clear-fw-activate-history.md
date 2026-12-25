---
title: "nvme-seagate-clear-fw-activate-history(1)"
name: "nvme-seagate-clear-fw-activate-history"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-seagate-clear-fw-activate-history/"
description: "nvme-seagate-clear-fw-activate-history – Clear the firmware activation history for a given Seagate device."
---

<p>nvme-seagate-clear-fw-activate-history – Clear the firmware activation history for a given Seagate device.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme seagate clear-fw-activate-history &lt;device&gt; [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This command will only work on Seagate devices supporting this feature. Not all commands work across all product families.</p>
<p>The <i>&lt;device&gt;</i> may be either an NVMe character device (ex: /dev/nvme0) or an nvme block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-s --save:: specifies that the controller shall save the attribute.</p> <h2>EXAMPLES</h2>
<p>Clear the FW Activation History for the given Seagate device.</p>
 <pre># nvme seagate clear-fw-activate-history /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
