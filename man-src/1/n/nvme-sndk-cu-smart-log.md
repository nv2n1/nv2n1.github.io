---
title: "nvme-sndk-cu-smart-log(1)"
name: "nvme-sndk-cu-smart-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-cu-smart-log/"
description: "nvme-sndk-cu-smart-log – Send NVMe Sandisk cu-smart-log Vendor Unique Command, return result"
---

<p>nvme-sndk-cu-smart-log – Send NVMe Sandisk cu-smart-log Vendor Unique Command, return result</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk cu-smart-log &lt;device&gt; [--output-format=&lt;normal|json&gt; -o &lt;normal|json&gt;]
                        [--uuid-index=&lt;uuid-index&gt; | -u &lt;uuid-index&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, retrieves and formats the Vendor Unique Sandisk 0xCA log page.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or block device (ex: /dev/nvme0n1).</p>
<p>This will only work on Sandisk devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, or <i>json</i>. Only one output format can be used at a time. Default is normal.</p>
<p>-u &lt;uuid-index&gt;, --uuid-index=&lt;uuid-index&gt;</p>
<p>Sets the uuid-index of the log page to be retrieved. Defaults to 0 if not given.</p> <h2>EXAMPLES</h2>
<p>•Has the program issue Sandisk cu-smart-log plugin Command :</p> <pre># nvme sndk cu-smart-log /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
