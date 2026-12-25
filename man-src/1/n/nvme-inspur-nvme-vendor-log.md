---
title: "nvme-inspur-nvme-vendor-log(1)"
name: "nvme-inspur-nvme-vendor-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-inspur-nvme-vendor-log/"
description: "nvme-inspur-nvme-vendor-log – Send NVMe Inspur Device Vendor log page request, returns result"
---

<p>nvme-inspur-nvme-vendor-log – Send NVMe Inspur Device Vendor log page request, returns result</p> <h2>SYNOPSIS</h2>
<pre><code>nvme inspur nvme-vendor-log &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the NVMe Inspur Device Vendor log page from the device and provides the returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, vendor log structure are printed in a readable format.</p> <h2>OPTIONS</h2>
<p>none</p> <h2>EXAMPLES</h2>
<p>•Print the Inspur Device Vendor log page in a human readable format:</p> <pre># nvme inspur nvme-vendor-log /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
