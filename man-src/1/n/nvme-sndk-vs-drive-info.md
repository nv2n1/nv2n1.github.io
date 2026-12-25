---
title: "nvme-sndk-vs-drive-info(1)"
name: "nvme-sndk-vs-drive-info"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-vs-drive-info/"
description: "nvme-sndk-vs-drive-info – Send the NVMe sndk vs-drive-info command, return result"
---

<p>nvme-sndk-vs-drive-info – Send the NVMe sndk vs-drive-info command, return result</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk vs-drive-info &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, send the unique sndk vs-drive-info command and provide the additional drive information.</p>
<p>The &lt;device&gt; parameter is mandatory and must be the NVMe character device (ex: /dev/nvme0).</p>
<p>This will only work on Sandisk devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OUTPUT EXPLANATION</h2>
<p>There are several different fields returned from this command depending on the drive:</p>
<p>Drive HW Revision</p>
<p>FTL Unit Size</p>
<p>Customer Serial Number</p>
<p>HyperScale Boot Version</p>
<p>TCG Device Ownership</p> <h2>EXAMPLE</h2>
<p># nvme sndk vs-drive-info /dev/nvme0</p> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
