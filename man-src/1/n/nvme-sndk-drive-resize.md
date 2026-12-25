---
title: "nvme-sndk-drive-resize(1)"
name: "nvme-sndk-drive-resize"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-drive-resize/"
description: "nvme-sndk-drive-resize – Send NVMe sndk Resize Vendor Unique Command, return result."
---

<p>nvme-sndk-drive-resize – Send NVMe sndk Resize Vendor Unique Command, return result.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk drive-resize &lt;device&gt; [--size=&lt;sz&gt; | -s &lt;sz&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends a Vendor Unique sndk Resize command.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>This will only work on Sandisk devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-s &lt;sz&gt;, --size=&lt;sz&gt;</p>
<p>The new size (in GB) to resize the drive to.</p> <h2>EXAMPLES</h2>
<p>•Has the program issue sndk Resize Vendor Unique Command :</p> <pre># nvme sndk drive-resize /dev/nvme0n1 --size=100</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
