---
title: "nvme-wdc-purge(1)"
name: "nvme-wdc-purge"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-wdc-purge/"
description: "nvme-wdc-purge – Send NVMe WDC Purge Vendor Unique Command, return result"
---

<p>nvme-wdc-purge – Send NVMe WDC Purge Vendor Unique Command, return result</p> <h2>SYNOPSIS</h2>
<pre><code>nvme wdc purge &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends a Vendor Unique WDC Purge command and provides the result.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>This will only work on WDC devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>No options yet.</p> <h2>EXAMPLES</h2>
<p>•Has the program issue WDC Purge Vendor Unique Command :</p> <pre># nvme wdc purge /dev/nvme0n1</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
