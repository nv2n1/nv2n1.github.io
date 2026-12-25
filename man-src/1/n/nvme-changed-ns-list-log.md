---
title: "nvme-changed-ns-list-log(1)"
name: "nvme-changed-ns-list-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-changed-ns-list-log/"
description: "nvme-changed-ns-list-log – Send NVMe Changed Namespace List log page request, returns result and log."
---

<p>nvme-changed-ns-list-log – Send NVMe Changed Namespace List log page request, returns result and log.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme changed-ns-list-log &lt;device&gt; [--raw-binary | -b]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the NVMe Changed Namespace List log page from an NVMe device and provides the returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and must be a NVMe character device (ex: /dev/nvme0).</p>
<p>On success, the returned Changed Namespace List log structure may be returned in one of several ways depending on the option flags; the structure may parsed by the program and printed in a readable format or the raw buffer may be printed to stdout for another program to parse.</p> <h2>OPTIONS</h2>
<p>-b, --raw-binary</p>
<p>Print the raw Changed Namespace List log buffer to stdout.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Print the Changed Namespace List Log page in a human readable format:</p> <pre># nvme changed-ns-list-log /dev/nvme0</pre> 
<p>•Print the raw Changed Namespace List log to a file:</p> <pre># nvme changed-ns-list-log /dev/nvme0 --raw-binary &gt; log.raw</pre> <p>It is probably a bad idea to not redirect stdout when using this mode.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
