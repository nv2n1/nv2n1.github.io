---
title: "nvme-wdc-get-pfail-dump(1)"
name: "nvme-wdc-get-pfail-dump"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-wdc-get-pfail-dump/"
description: "nvme-wdc-get-pfail-dump – Retrieve WDC device's pfail crash dump."
---

<p>nvme-wdc-get-pfail-dump – Retrieve WDC device's pfail crash dump.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme wdc get-pfail-dump &lt;device&gt; [--output-file=&lt;FILE&gt;, -o &lt;FILE&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends the WDC vendor unique pfail crash dump request and saves the result to file. In current implementation pfail crash dump is captured if it is present. On success it will save the dump in file with appropriate suffix. Note that this command will clear the available dump from the device on success.</p>
<p>The &lt;device&gt; parameter is mandatory NVMe character device (ex: /dev/nvme0).</p>
<p>This will only work on WDC devices supporting this feature. Results for any other device are undefined.</p> <h2>OPTIONS</h2>
<p>-o &lt;FILE&gt;, --output-file=&lt;FILE&gt;</p>
<p>Output file; defaults to device serial number followed by &quot;pfail_dump&quot; suffix</p> <h2>EXAMPLES</h2>
<p>•Gets the pfail crash dump from the device and saves to default file in current directory (e.g. STM00019F3F9_pfail_dump.bin):</p> <pre># nvme wdc get-pfail-dump /dev/nvme0</pre> 
<p>•Gets the pfail crash dump from the device and saves to defined file in current directory (e.g. testSTM00019F3F9_pfail_dump.bin):</p> <pre># nvme wdc get-pfail-dump /dev/nvme0 -o test</pre> 
<p>•Gets the pfail crash dump from the device and saves to defined file with pathname (e.g. /tmp/testSTM00019F3F9_pfail_dump.bin):</p> <pre># nvme wdc get-pfail-dump /dev/nvme0 -o /tmp/test</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
