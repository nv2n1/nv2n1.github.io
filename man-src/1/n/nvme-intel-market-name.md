---
title: "nvme-intel-market-name(1)"
name: "nvme-intel-market-name"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-intel-market-name/"
description: "nvme-intel-market-name – Send NVMe Identify Controller, return result and structure"
---

<p>nvme-intel-market-name – Send NVMe Identify Controller, return result and structure</p> <h2>SYNOPSIS</h2>
<pre><code>nvme intel market-name &lt;device&gt; [--raw-binary | -b]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, retrieves intel vendor specific marketing name log page and provides the result and returned structure. The output is simply the marketing name used to identify what kind of device it is.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the structure may be returned in one of several ways depending on the option flags; the structure may be parsed by the program or the raw buffer may be printed to stdout.</p> <h2>OPTIONS</h2>
<p>-b, --raw-binary</p>
<p>Print the raw buffer to stdout. Structure is not parsed by program. This overrides the vendor specific and human readable options.</p> <h2>EXAMPLES</h2>
<p>•Get the marketing name</p> <pre># nvme intel market-name /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
