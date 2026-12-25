---
title: "nvme-wdc-cap-diag(1)"
name: "nvme-wdc-cap-diag"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-wdc-cap-diag/"
description: "nvme-wdc-cap-diag – Retrieve WDC device's diagnostic log and save to file."
---

<p>nvme-wdc-cap-diag – Retrieve WDC device's diagnostic log and save to file.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme wdc cap-diag &lt;device&gt; [--output-file=&lt;FILE&gt;, -o &lt;FILE&gt;] [--transfer-size=&lt;SIZE&gt;, -s &lt;SIZE&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends the WDC Vendor Unique Capture-Diagnostics request and saves the result to a file.</p>
<p>The &lt;device&gt; parameter is mandatory NVMe character device (ex: /dev/nvme0).</p>
<p>This will only work on WDC devices supporting this feature. Results for any other device are undefined.</p> <h2>OPTIONS</h2>
<p>-o &lt;FILE&gt;, --output-file=&lt;FILE&gt;</p>
<p>Output file; defaults to device serial number followed by &quot;cap_diag&quot; suffix</p>
<p>-s &lt;SIZE&gt;, --transfer-size=&lt;SIZE&gt;</p>
<p>Transfer size; defaults to 0x10000 (65536 decimal) bytes</p> <h2>EXAMPLES</h2>
<p>•Gets the capture diagnostics log from the device and saves to default file in current directory (e.g. STM00019F3F9cap_diag.bin):</p> <pre># nvme wdc cap-diag /dev/nvme0</pre> 
<p>•Gets the capture diagnostics log from the device and saves to defined file in current directory (e.g. testSTM00019F3F9cap_diag.bin):</p> <pre># nvme wdc cap-diag /dev/nvme0 -o test</pre> 
<p>•Gets the capture diagnostics log from the device and saves to defined file with pathname (e.g. /tmp/testSTM00019F3F9cap_diag.bin):</p> <pre># nvme wdc cap-diag /dev/nvme0 -o /tmp/test</pre> 
<p>•Gets the capture diagnostics log from the device transferring the data in 64k chunks and saves to default file in current directory (e.g. STM00019F3F9internal_fw_log.bin):</p> <pre># nvme wdc cap-diag /dev/nvme0 -s 0x10000</pre> 
<p>•Gets the capture diagnostics log from the device transferring the data in 16k chunks and saves to default file in current directory (e.g. STM00019F3F9internal_fw_log.bin):</p> <pre># nvme wdc cap-diag /dev/nvme0 -s 16384</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
