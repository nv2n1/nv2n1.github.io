---
title: "nvme-solidigm-vs-drive-info(1)"
name: "nvme-solidigm-vs-drive-info"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-solidigm-vs-drive-info/"
description: "nvme-solidigm-vs-drive-info – Retrieve drive information"
---

<p>nvme-solidigm-vs-drive-info – Retrieve drive information</p> <h2>SYNOPSIS</h2>
<pre><code>nvme solidigm vs-drive-info &lt;device&gt; [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves and displays vendor-specific drive information for the given Solidigm NVMe device. This command provides additional details about the drive that may not be available through standard NVMe commands.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i> or <i>json</i>. Only one output format can be used at a time.</p> <h2>EXAMPLES</h2>
<p>•Retrieve and display the drive information:</p> <pre># nvme solidigm vs-drive-info /dev/nvme0</pre> 
<p>•Retrieve the drive information in JSON format:</p> <pre># nvme solidigm vs-drive-info /dev/nvme0 -o json</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
