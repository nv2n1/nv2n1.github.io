---
title: "nvme-solidigm-temp-stats(1)"
name: "nvme-solidigm-temp-stats"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-solidigm-temp-stats/"
description: "nvme-solidigm-temp-stats – Retrieve Temperature Statistics log"
---

<p>nvme-solidigm-temp-stats – Retrieve Temperature Statistics log</p> <h2>SYNOPSIS</h2>
<pre><code>nvme solidigm temp-stats &lt;device&gt; [--raw-binary | -b]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves and displays the Temperature Statistics log for the given Solidigm NVMe device. This log provides detailed temperature-related information.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-b, --raw-binary</p>
<p>Dump output in binary format. This option will display the raw data instead of interpreting it.</p> <h2>EXAMPLES</h2>
<p>•Retrieve and display the temperature statistics log:</p> <pre># nvme solidigm temp-stats /dev/nvme0</pre> 
<p>•Retrieve the temperature statistics log in raw binary format:</p> <pre># nvme solidigm temp-stats /dev/nvme0 --raw-binary</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
