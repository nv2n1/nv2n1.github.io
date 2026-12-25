---
title: "nvme-disconnect-all(1)"
name: "nvme-disconnect-all"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-disconnect-all/"
description: "nvme-disconnect-all – Disconnect from all connected Fabrics controllers."
---

<p>nvme-disconnect-all – Disconnect from all connected Fabrics controllers.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme disconnect-all [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Disconnects and removes all existing NVMe over Fabrics controllers.</p>
<p>See the documentation for the nvme-disconnect(1) command for further background.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Disconnect all existing nvme controllers:</p> <pre># nvme disconnect-all</pre> <h2>SEE ALSO</h2>
<p>nvme-disconnect(1)</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
