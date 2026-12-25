---
title: "nvme-sndk-clear-fw-activate-history(1)"
name: "nvme-sndk-clear-fw-activate-history"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-clear-fw-activate-history/"
description: "nvme-sndk-clear-fw-activate-history – Clears the firmware activate history table."
---

<p>nvme-sndk-clear-fw-activate-history – Clears the firmware activate history table.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk clear-fw-activate-history &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends the sndk vendor unique clear fw activate history command.</p>
<p>The &lt;device&gt; parameter is mandatory and must be the NVMe character device (ex: /dev/nvme0).</p>
<p>This will only work on Sandisk devices supporting this feature. Results for any other device are undefined.</p> <h2>OPTIONS</h2>
<p>None</p> <h2>EXAMPLES</h2>
<p>•Clears the firmware activate history table:</p> <pre># nvme sndk clear-fw-activate-history /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
