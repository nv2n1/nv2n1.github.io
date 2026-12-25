---
title: "nvme-primary-ctrl-caps(1)"
name: "nvme-primary-ctrl-caps"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-primary-ctrl-caps/"
description: "nvme-primary-ctrl-caps – Send identify Primary Controller Caps, return result and structure"
---

<p>nvme-primary-ctrl-caps – Send identify Primary Controller Caps, return result and structure</p> <h2>SYNOPSIS</h2>
<pre><code>nvme primary-ctrl-caps &lt;device&gt; [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends an identify primary Controller caps command and provides the result and returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the structure may be returned in one of several ways depending on the option flags; the structure may be parsed by the program or the raw buffer may be printed to stdout.</p> <h2>OPTIONS</h2>
<p>-H, --human-readable</p>
<p>This option will parse and format many of the bit fields into human-readable formats.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Get Primary Ctrl Caps of the device in default format</p> <pre># nvme primary-ctrl-caps /dev/nvme0</pre> 
<p>•Has the program interpret the returned buffer and display the known fields in a human readable format:</p> <pre># nvme primary-ctrl-caps /dev/nvme0 --human-readable
# nvme primary-ctrl-caps /dev/nvme0 -H</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
