---
title: "nvme-wdc-drive-log(1)"
name: "nvme-wdc-drive-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-wdc-drive-log/"
description: "nvme-wdc-drive-log – Retrieve WDC device's drive log and save to file."
---

<p>nvme-wdc-drive-log – Retrieve WDC device's drive log and save to file.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme wdc drive-log &lt;device&gt; [--output-file=&lt;FILE&gt;, -o &lt;FILE&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends the wdc vendor unique drive log request and saves the result to a file.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>This will only work on WDC devices supporting this feature. Results for any other device are undefined.</p> <h2>OPTIONS</h2>
<p>-o &lt;FILE&gt;, --output-file=&lt;FILE&gt;</p>
<p>Output file; defaults to device serial number followed by &quot;drive_log&quot; suffix</p> <h2>EXAMPLES</h2>
<p>•Gets the drive log from the device and saves to default file in current directory (e.g. STM00019F3F9drive_log.bin):</p> <pre># nvme wdc drive-log /dev/nvme0</pre> 
<p>•Gets the drive log from the device and saves to defined file in current directory (e.g. testSTM00019F3F9drive_log.bin):</p> <pre># nvme wdc drive-log /dev/nvme0 -o test</pre> 
<p>•Gets the drive log from the device and saves to defined file with pathname (e.g. /tmp/testSTM00019F3F9drive_log.bin):</p> <pre># nvme wdc drive-log /dev/nvme0 -o /tmp/test</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
