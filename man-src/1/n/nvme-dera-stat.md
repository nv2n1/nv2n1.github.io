---
title: "nvme-dera-stat(1)"
name: "nvme-dera-stat"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-dera-stat/"
description: "nvme-dera-stat – Send NVMe Dera Device status and Additional SMART log page request, returns result and log"
---

<p>nvme-dera-stat – Send NVMe Dera Device status and Additional SMART log page request, returns result and log</p> <h2>SYNOPSIS</h2>
<pre><code>nvme dera stat &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the NVMe Dera Device status and Additional SMART log page from the device and provides the returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the returned status and smart log structure are printed in a readable format.</p> <h2>OPTIONS</h2>
<p>none</p> <h2>EXAMPLES</h2>
<p>•Print the Dera Device status and Additional SMART log page in a human readable format:</p> <pre># nvme dera stat /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
