---
title: "nvme-ana-log(1)"
name: "nvme-ana-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-ana-log/"
description: "nvme-ana-log – Send NVMe ANA log page request, returns result and log"
---

<p>nvme-ana-log – Send NVMe ANA log page request, returns result and log</p> <h2>SYNOPSIS</h2>
<pre><code>nvme ana-log &lt;device&gt; [--groups | -g]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the NVMe Asymmetric Namespace Access log page from an NVMe device and provides the returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory NVMe character device (ex: /dev/nvme0).</p>
<p>On success, the returned ANA log structure may be returned in one of several ways depending on the option flags; the structure may parsed by the program and printed in a readable format or the raw buffer may be printed to stdout for another program to parse.</p> <h2>OPTIONS</h2>
<p>-g, --groups</p>
<p>Return the list of ANA groups without the namespace listing.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Print the ANA log page in a human readable format:</p>
 <pre># nvme ana-log /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
