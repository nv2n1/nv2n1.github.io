---
title: "nvme-toshiba-vs-internal-log(1)"
name: "nvme-toshiba-vs-internal-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-toshiba-vs-internal-log/"
description: "nvme-toshiba-vs-internal-log – Retrieve a Toshiba device's vendor specific internal log and either save to file or dump the contents."
---

<p>nvme-toshiba-vs-internal-log – Retrieve a Toshiba device's vendor specific internal log and either save to file or dump the contents.</p> <h2>SYNOPSIS</h2>
<pre><code>'nvme toshiba vs-internal-log ' &lt;device&gt;
                [--output-file=&lt;FILE&gt;, -o &lt;FILE&gt;] (optional)
                [--saved-log, -s] (optional)</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends the Toshiba internal device log request and either saves the result to a file or dumps the content to stdout.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>The log is associated with the controller rather than any namespaces.</p>
<p>Two logs exist, the current log and the previous log.</p>
<p>This will only work on Toshiba devices supporting this feature.</p>
<p>Note: The logs are quite large - typically 100’s of MB. This command can take several minutes to complete. A progress runner is included when data is written to file and a page count is included in the stdout dump.</p> <h2>OPTIONS</h2>
<p>-o &lt;FILE&gt;, --output-file=&lt;FILE&gt;</p>
<p>Output binary file. Defaults to text-formatted dump to stdout</p>
<p>-p, --prev-log</p>
<p>Use previous log contents. Defaults to the current log contents.</p> <h2>EXAMPLES</h2>
<p>•Get the current log from the device and dump it to stdout:</p> <pre># nvme toshiba internal-log /dev/nvme0</pre> 
<p>•Get the previous log from the device and save to a binary file:</p> <pre># nvme toshiba internal-log /dev/nvme0 --output-file=log.bin --prev-log</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
