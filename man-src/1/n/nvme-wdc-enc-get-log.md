---
title: "nvme-wdc-enc-get-log(1)"
name: "nvme-wdc-enc-get-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-wdc-enc-get-log/"
description: "nvme-wdc-enc-get-log – Send NVMe WDC enc-get-log Vendor Unique Command, return result."
---

<p>nvme-wdc-enc-get-log – Send NVMe WDC enc-get-log Vendor Unique Command, return result.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme wdc enc-get-log &lt;device&gt; [--log-id=&lt;NUM&gt;, -l &lt;NUM&gt;]
                        [--output-file=&lt;FILE&gt;, -o &lt;FILE&gt;]
                        [--transfer-size=&lt;SIZE&gt;, -s &lt;SIZE&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, send a Vendor Unique WDC enc-get-log command and output the Enclosure logs.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0).</p>
<p>The --log-id=&lt;NUM&gt;, -l &lt;NUM&gt; parameter is mandatory and may be either 0xd1, 0xd2, 0xd3, 0xd4, 0xe2 and 0xe4.</p>
<p>This will only work on WDC devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns the enclosure log data, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-o &lt;FILE&gt;, --output-file=&lt;FILE&gt;</p>
<p>Output file pathname</p>
<p>-s &lt;SIZE&gt;, --transfer-size=&lt;NUM&gt;</p>
<p>Data retrieval transfer size, maximum transfer size should be 0x2000 (decimal 8192)</p> <h2>EXAMPLES</h2>
<p>•Gets the enclosure log from the device based on the log id(0xd1) with transfer size(0x2000) and saves to defined file in current directory:</p> <pre># nvme wdc enc-get-log /dev/nvme0 -l 0xd1 -o d1_log.bin -s 0x2000</pre> 
<p>•Gets the enclosure log from the device based on the log id(0xd2) with default transfer size(0x1000) and saves to defined file in current directory:</p> <pre># nvme wdc enc-get-log /dev/nvme0 -l 0xd2 -o d1_log.bin</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
