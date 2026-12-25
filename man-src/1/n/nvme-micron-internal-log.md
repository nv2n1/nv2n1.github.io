---
title: "nvme-micron-internal-log(1)"
name: "nvme-micron-internal-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-micron-internal-log/"
description: "nvme-micron-internal-log – Retrieve Micron device's internal logs and save to given zip file."
---

<p>nvme-micron-internal-log – Retrieve Micron device's internal logs and save to given zip file.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme micron vs-internal-log &lt;device&gt; [--package=&lt;FILE&gt;, -p &lt;FILE&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the given NVMe device, sends the Micron vendor specific device commands to retrieve various logs (in binary format) and compresses them and saves into specified zip file. These vendor unique logs can be analyzed with Micron Technical support team for any device specific issues.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>This will only work on Micron devices devices of model numbers 9200 and 54XX. Support for new devices may be added subsequently. Results for any other device are undefined.</p> <h2>OPTIONS</h2>
<p>-l &lt;FILE&gt;, --package=&lt;FILE&gt;</p>
<p>name of the file (with .zip extension) to save the device logs</p> <h2>EXAMPLES</h2>
<p>•Gets the logs from the device and saves to micron_logs.zip file</p> <pre># nvme micron vs-internal-log /dev/nvme0 --package=micron_logs.zip</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
