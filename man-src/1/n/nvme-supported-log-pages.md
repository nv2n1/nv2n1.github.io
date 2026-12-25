---
title: "nvme-supported-log-pages(1)"
name: "nvme-supported-log-pages"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-supported-log-pages/"
description: "nvme-supported-log-pages – Send NVMe Supported Log pages request, returns result and log"
---

<p>nvme-supported-log-pages – Send NVMe Supported Log pages request, returns result and log</p> <h2>SYNOPSIS</h2>
<pre><code>nvme supported-log-pages &lt;device&gt; [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the NVMe supported log pages details from an NVMe device and provides the returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and should be the NVMe character device (ex: /dev/nvme0).</p>
<p>On success, the returned supported log pages log structure will be printed for each command that is supported.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output. Show more information including LID Supported (LSUPP) and Index Offset Supported (IOP) details.</p> <h2>EXAMPLES</h2>
<p>No examples provided yet.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
