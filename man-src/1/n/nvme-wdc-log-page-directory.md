---
title: "nvme-wdc-log-page-directory(1)"
name: "nvme-wdc-log-page-directory"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-wdc-log-page-directory/"
description: "nvme-wdc-log-page-directory – Retrieves the list of Log IDs supported by the drive"
---

<p>nvme-wdc-log-page-directory – Retrieves the list of Log IDs supported by the drive</p> <h2>SYNOPSIS</h2>
<pre><code>nvme wdc log-page-directory &lt;device&gt; [--output-format=&lt;normal|json|binary&gt; -o &lt;normal|json|binary&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, retrieves the log page directory which contains the list of log page IDs supported by the drive. The --output-format option will format the output as specified.</p>
<p>The &lt;device&gt; parameter is mandatory and must be the NVMe character device (ex: /dev/nvme0).</p>
<p>This will only work on WDC devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns the log page directory information, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i>, or <i>binary</i>. Only one output format can be used at a time. The default is normal.</p> <h2>EXAMPLES</h2>
<p>•WDC log-page-directory example command :</p> <pre># nvme wdc log-page-directory /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
