---
title: "nvme-solidigm-market-log(1)"
name: "nvme-solidigm-market-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-solidigm-market-log/"
description: "nvme-solidigm-market-log – Retrieve Market Log"
---

<p>nvme-solidigm-market-log – Retrieve Market Log</p> <h2>SYNOPSIS</h2>
<pre><code>nvme solidigm market-log &lt;device&gt; [--raw-binary | -b]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves and displays the Solidigm Marketing Name log for the given NVMe device.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-b, --raw-binary</p>
<p>Output the raw log data in binary format.</p> <h2>EXAMPLES</h2>
<p>•Retrieve and display the marketing name log:</p> <pre># nvme solidigm market-log /dev/nvme0</pre> 
<p>•Retrieve the raw binary data of the marketing name log:</p> <pre># nvme solidigm market-log /dev/nvme0 --raw-binary</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
