---
title: "nvme-transcend-badblock(1)"
name: "nvme-transcend-badblock"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-transcend-badblock/"
description: "nvme-transcend-badblock – Retrieve Transcend NVMe device's bad blocks."
---

<p>nvme-transcend-badblock – Retrieve Transcend NVMe device's bad blocks.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme transcend badblock &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends the Transcend vendor command and return the bad block of the device.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the returned value would print the amount of bad blocks.</p> <h2>OPTIONS</h2>
<p>none</p> <h2>EXAMPLES</h2>
<p>•Print the Transcend device’s bad blocks in a human readable format:</p> <pre># nvme transcend badblock /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
