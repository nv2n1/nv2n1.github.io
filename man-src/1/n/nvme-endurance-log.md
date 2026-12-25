---
title: "nvme-endurance-log(1)"
name: "nvme-endurance-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-endurance-log/"
description: "nvme-endurance-log – Send NVMe Endurance log page request, returns result and log"
---

<p>nvme-endurance-log – Send NVMe Endurance log page request, returns result and log</p> <h2>SYNOPSIS</h2>
<pre><code>nvme endurance-log &lt;device&gt; [--group-id=&lt;group&gt; | -g &lt;group&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the NVMe Endurance log page from an NVMe device and provides the returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the returned endurance log structure may be returned in one of several ways depending on the option flags; the structure may parsed by the program and printed in a readable format, the raw buffer may be printed to stdout for another program to parse, or reported in json format.</p> <h2>OPTIONS</h2>
<p>-g &lt;group&gt;, --group-id=&lt;group&gt;</p>
<p>The endurance group identifier.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Print the Endurance log page in a human readable format:</p> <pre># nvme endurance-log /dev/nvme0</pre> 
<p>•Print the raw Endurance log to a file:</p> <pre># nvme endurance-log /dev/nvme0 --output=binary &gt; endurance_log.raw</pre> <p>It is probably a bad idea to not redirect stdout when using this mode.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
