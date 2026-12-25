---
title: "nvme-toshiba-vs-smart-add-log(1)"
name: "nvme-toshiba-vs-smart-add-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-toshiba-vs-smart-add-log/"
description: "nvme-toshiba-vs-smart-add-log – Retrieve a Toshiba device's vendor specific extended SMART log page contents and either save to file or dump the contents."
---

<p>nvme-toshiba-vs-smart-add-log – Retrieve a Toshiba device's vendor specific extended SMART log page contents and either save to file or dump the contents.</p> <h2>SYNOPSIS</h2>
<pre><code>'nvme toshiba vs-smart-add-log ' &lt;device&gt; [--log=&lt;NUM&gt;, -l &lt;NUM&gt;]
                [--namespace-id=&lt;NUM&gt;, -n &lt;NUM&gt;]
                [--output-file=&lt;FILE&gt;, -o &lt;FILE&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends the Toshiba vendor log request and either saves the result to a file or dumps the content to stdout.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>The log contents may be associated with the controller, in which case the namespace parameter is ignored.</p>
<p>Two logs exist, page 0xC0 (log page directory) and page 0xCA (vendor log page)</p>
<p>This will only work on Toshiba devices supporting this feature.</p> <h2>OPTIONS</h2>
<p>-l &lt;NUM&gt;, --log=&lt;NUM&gt;</p>
<p>Log page: 0xC0 or 0xCA (defaults to 0xCA)</p>
<p>-n &lt;NUM&gt;, --namespace-id=&lt;NUM&gt;, -o &lt;FILE&gt;, --output-file=&lt;FILE&gt;</p>
<p>Output binary file. Defaults to text-formatted dump to stdout</p> <h2>EXAMPLES</h2>
<p>•Get the current log from the device and dumps it to stdout:</p> <pre># nvme toshiba vs-smart-add-log /dev/nvme0</pre> 
<p>•Get the contents of log page 0xC0 from the device and save to a binary file:</p> <pre># nvme toshiba vs-smart-add-log /dev/nvme0 --output-file=log.bin --log=0xC0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
