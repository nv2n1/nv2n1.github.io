---
title: "nvme-solidigm-log-page-directory(1)"
name: "nvme-solidigm-log-page-directory"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-solidigm-log-page-directory/"
description: "nvme-solidigm-log-page-directory – Retrieve log page directory"
---

<p>nvme-solidigm-log-page-directory – Retrieve log page directory</p> <h2>SYNOPSIS</h2>
<pre><code>nvme solidigm log-page-directory &lt;device&gt; [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves and displays the log page directory for the given Solidigm NVMe device. This command provides information about the available log pages and their characteristics.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i> or <i>json</i>. Only one output format can be used at a time.</p> <h2>EXAMPLES</h2>
<p>•Retrieve and display the log page directory:</p> <pre># nvme solidigm log-page-directory /dev/nvme0</pre> 
<p>•Retrieve the log page directory in JSON format:</p> <pre># nvme solidigm log-page-directory /dev/nvme0 -o json</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
