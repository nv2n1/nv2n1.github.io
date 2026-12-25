---
title: "nvme-lba-status-log(1)"
name: "nvme-lba-status-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-lba-status-log/"
description: "nvme-lba-status-log – Send LBA Status Log Page request returns result and log"
---

<p>nvme-lba-status-log – Send LBA Status Log Page request returns result and log</p> <h2>SYNOPSIS</h2>
<pre><code>nvme lba-status-log &lt;device&gt; [--rae | -r]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the NVMe LBA Status Log Page from an NVMe device and provides the returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the returned LBA Status Log Page structure may be returned in one of several ways depending on the option flags; the structure may parsed by the program and printed in a readable format or the raw buffer may be printed to stdout for another program to parse.</p> <h2>OPTIONS</h2>
<p>-r, --rae</p>
<p>Retain an Asynchronous Event.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Print the LBA Status Log page in a normal readable format:</p> <pre># nvme lba-status-log /dev/nvme0</pre> 
<p>•Show the output in json format</p> <pre># nvme lba-status-log /dev/nvme0 -o json
+
NVME</pre> <p>Part of the nvme-user suite</p>
