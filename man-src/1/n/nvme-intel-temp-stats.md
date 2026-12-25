---
title: "nvme-intel-temp-stats(1)"
name: "nvme-intel-temp-stats"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-intel-temp-stats/"
description: "nvme-intel-temp-stats – Send NVMe SMART log page request, returns result and log"
---

<p>nvme-intel-temp-stats – Send NVMe SMART log page request, returns result and log</p> <h2>SYNOPSIS</h2>
<pre><code>nvme intel temp-stats &lt;device&gt; [--raw-binary | -b]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the NVMe Intel Additional SMART log page from the device and provides the returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the returned smart log structure may be returned in one of several ways depending on the option flags; the structure may parsed by the program and printed in a readable format or the raw buffer may be printed to stdout for another program to parse.</p> <h2>OPTIONS</h2>
<p>-b, --raw-binary</p>
<p>Print the raw temperature stats log buffer to stdout.</p> <h2>EXAMPLES</h2>
<p>•Print the temperature stats log page in a human readable format:</p> <pre># nvme intel temp-stats /dev/nvme0</pre> 
<p>•Print the raw SMART log to a file:</p> <pre># nvme intel temp-stats /dev/nvme0 --raw-binary &gt; temp_stats_log.raw</pre> <p>It is probably a bad idea to not redirect stdout when using this mode.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
