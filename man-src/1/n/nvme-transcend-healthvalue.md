---
title: "nvme-transcend-healthvalue(1)"
name: "nvme-transcend-healthvalue"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-transcend-healthvalue/"
description: "nvme-transcend-healthvalue – Use NVMe SMART table to analyze the health value of Transcend device."
---

<p>nvme-transcend-healthvalue – Use NVMe SMART table to analyze the health value of Transcend device.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme transcend healthvalue &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the NVMe Device SMART log page from the Transcend device and evaluate health status of Transcend device.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the returned value would print health percentage value.</p> <h2>OPTIONS</h2>
<p>none</p> <h2>EXAMPLES</h2>
<p>•Print the Transcend Device health value in a human readable format:</p> <pre># nvme transcend healthvalue /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
