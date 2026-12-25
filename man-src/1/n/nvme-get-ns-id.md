---

title: "nvme-get-ns-id(1)"
name: "nvme-get-ns-id"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-get-ns-id/"
description: "nvme-get-ns-id – Retrieves the namespace ID for an NVMe block device"
---

<p>nvme-get-ns-id – Retrieves the namespace ID for an NVMe block device</p> <h2>SYNOPSIS</h2>
<pre><code>nvme get-ns-id &lt;device&gt; [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the namespace ID for an NVMe block device. The &lt;device&gt; param is mandatory and must be an NVMe block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Shows the namespace id for the given block device:</p> <pre># nvme get-ns-id /dev/nvme0n1</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
