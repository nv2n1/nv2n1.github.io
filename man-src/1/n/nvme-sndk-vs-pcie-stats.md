---
title: "nvme-sndk-vs-pcie-stats(1)"
name: "nvme-sndk-vs-pcie-stats"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-vs-pcie-stats/"
description: "nvme-sndk-vs-pcie-stats – Send the NVMe sndk vs-pcie-stats command, return result"
---

<p>nvme-sndk-vs-pcie-stats – Send the NVMe sndk vs-pcie-stats command, return result</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk vs-pcie-stats &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, send the unique sndk vs-pcie-stats command and return the pcie statistics data.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0).</p>
<p>This will only work on Sandisk devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, or <i>json</i>. Only one output format can be used at a time. Default is normal.</p> <h2>EXAMPLES</h2>
<p>•Has the program issue sndk vs-pcie-stats command :</p> <pre># nvme sndk vs-pcie-stats /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
