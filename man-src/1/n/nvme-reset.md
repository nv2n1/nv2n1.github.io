---

title: "nvme-reset(1)"
name: "nvme-reset"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-reset/"
description: "nvme-reset – Reset the nvme controller."
---

<p>nvme-reset – Reset the nvme controller.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme reset &lt;device&gt; [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Requests NVMe controller reset. The &lt;device&gt; param is mandatory and must be an NVMe character device (ex: /dev/nvme0).</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Resets the controller.</p> <pre># nvme reset /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
