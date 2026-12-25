---
title: "nvme-intel-lat-stats(1)"
name: "nvme-intel-lat-stats"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-intel-lat-stats/"
description: "nvme-intel-lat-stats – Send NVMe Identify Controller, return result and structure"
---

<p>nvme-intel-lat-stats – Send NVMe Identify Controller, return result and structure</p> <h2>SYNOPSIS</h2>
<pre><code>nvme intel lat-stats &lt;device&gt; [--write | -w] [--raw-binary | -b]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, retrieves intel vendor specific latency statistics and provides the result and returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the structure may be returned in one of several ways depending on the option flags; the structure may be parsed by the program or the raw buffer may be printed to stdout.</p> <h2>OPTIONS</h2>
<p>-b, --raw-binary</p>
<p>Print the raw buffer to stdout. Structure is not parsed by program. This overrides the vendor specific and human readable options.</p>
<p>-w, --write</p>
<p>Get write statistics. Read statistics are returned by default.</p> <h2>EXAMPLES</h2>
<p>•Get the read statistics</p> <pre># nvme intel lat-stats /dev/nvme0</pre> 
<p>•Get the write statistics</p> <pre># nvme intel lat-stats /dev/nvme0 -w</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
