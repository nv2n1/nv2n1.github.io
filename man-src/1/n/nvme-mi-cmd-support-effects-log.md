---
title: "nvme-mi-cmd-support-effects-log(1)"
name: "nvme-mi-cmd-support-effects-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-mi-cmd-support-effects-log/"
description: "nvme-mi-cmd-support-effects-log – Send NVMe MI Command Support and Effects log, returns results and structure"
---

<p>nvme-mi-cmd-support-effects-log – Send NVMe MI Command Support and Effects log, returns results and structure</p> <h2>SYNOPSIS</h2>
<pre><code>nvme-mi-cmd-support-effects-log &lt;device&gt; [--human-readable | -H]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends an MI Command Support and Effects log (id 13h) and provides the result and returned log structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the structure may be returned in one of several ways depending on the option flags; the structure may be parsed by the program or the raw buffer may be printed to stdout.</p> <h2>OPTIONS</h2>
<p>-H, --human-readable</p>
<p>This option will parse and format many of the bit fields into human-readable formats.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>nvme mi-cmd-support-effects-log /dev/nvme0 -H</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
