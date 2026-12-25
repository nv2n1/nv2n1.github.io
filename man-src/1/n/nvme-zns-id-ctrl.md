---
title: "nvme-zns-id-ctrl(1)"
name: "nvme-zns-id-ctrl"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-zns-id-ctrl/"
description: "nvme-zns-id-ctrl – Send NVMe Zoned Command Set Identify Controller, return result and structure"
---

<p>nvme-zns-id-ctrl – Send NVMe Zoned Command Set Identify Controller, return result and structure</p> <h2>SYNOPSIS</h2>
<pre><code>nvme zns id-ctrl &lt;device&gt; [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends the zoned command set’s identify controller command and provides the result and returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the data structure returned by the device will be decoded and displayed in one of several ways.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i>, or <i>binary</i>. Only one output format can be used at a time.</p> <h2>EXAMPLES</h2>
<p>•Has the program interpret the returned buffer and display the known fields in a human readable format:</p> <pre># nvme zns id-ctrl /dev/nvme0</pre> 
<p>•Show the output in json format</p> <pre># nvme zns id-ctrl /dev/nvme0 -o json</pre> <h2>NVME</h2>
<p>Part of nvme-cli</p>
