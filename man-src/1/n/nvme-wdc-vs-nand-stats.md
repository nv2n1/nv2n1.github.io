---
title: "nvme-wdc-vs-nand-stats(1)"
name: "nvme-wdc-vs-nand-stats"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-wdc-vs-nand-stats/"
description: "nvme-wdc-vs-nand-stats – Send NVMe WDC vs-nand-stats Vendor Unique Command, return result"
---

<p>nvme-wdc-vs-nand-stats – Send NVMe WDC vs-nand-stats Vendor Unique Command, return result</p> <h2>SYNOPSIS</h2>
<pre><code>nvme wdc vs-nand-stats &lt;device&gt; [--output-format=&lt;normal|json&gt; -o &lt;normal|json&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, send a Vendor Unique WDC vs-nand-stats command and output the NAND statistics. The --output-format option will format the output as specified.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0).</p>
<p>This will only work on WDC devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns the NAND statistics, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, or <i>json</i>. Only one output format can be used at a time. Default is normal.</p> <h2>EXAMPLES</h2>
<p>•Has the program issue WDC vs-nand-stats Vendor Unique Command :</p> <pre># nvme wdc vs-nand-stats /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
