---
title: "nvme-effects-log(1)"
name: "nvme-effects-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-effects-log/"
description: "nvme-effects-log – Send NVMe Command Effects log page request, returns result and log"
---

<p>nvme-effects-log – Send NVMe Command Effects log page request, returns result and log</p> <h2>SYNOPSIS</h2>
<pre><code>nvme effects-log &lt;device&gt; [--human-readable | -H] [--raw-binary | -b]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the NVMe Command Effects log page from an NVMe device and provides the returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and should be the NVMe character device (ex: /dev/nvme0).</p>
<p>On success, the returned command effects log structure will be printed for each command that is supported.</p> <h2>OPTIONS</h2>
<p>-H, --human-readable</p>
<p>This option will parse and format many of the bit fields into a human-readable format.</p>
<p>-b, --raw-binary</p>
<p>This option will print the raw buffer to stdout. Structure is not parsed by program. This overrides the human-readable option.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>•Print the effects log page in a human readable format:</p> <pre># nvme effects-log /dev/nvme0</pre> 
<p>•Have the program return the raw structure in binary:</p> <pre># nvme effects-log /dev/nvme0 --raw-binary &gt; effects_log.raw
# nvme effects-log /dev/nvme0 -b &gt; effects_log.raw</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
