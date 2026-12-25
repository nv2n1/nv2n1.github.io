---
title: "nvme-wdc-id-ctrl(1)"
name: "nvme-wdc-id-ctrl"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-wdc-id-ctrl/"
description: "nvme-wdc-id-ctrl – Send NVMe Identify Controller, return result and structure"
---

<p>nvme-wdc-id-ctrl – Send NVMe Identify Controller, return result and structure</p> <h2>SYNOPSIS</h2>
<pre><code>nvme wdc id-ctrl &lt;device&gt; [--vendor-specific | -v] [--raw-binary | -b]
                        [--human-readable | -H]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends an identify controller command and provides the result and returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>This will only work on WDC devices supporting this feature. Results for any other device are undefined.</p>
<p>On success, the structure may be returned in one of several ways depending on the option flags; the structure may be parsed by the program or the raw buffer may be printed to stdout.</p>
<p>If having the program decode the output for readability, this version will decode WDC vendor unique portions of the structure.</p> <h2>OPTIONS</h2>
<p>-b, --raw-binary</p>
<p>Print the raw buffer to stdout. Structure is not parsed by program. This overrides the vendor specific and human readable options.</p>
<p>-v, --vendor-specific</p>
<p>In addition to parsing known fields, this option will dump the vendor specific region of the structure in hex with ascii interpretation.</p>
<p>-H, --human-readable</p>
<p>This option will parse and format many of the bit fields into human-readable formats.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i>, or <i>binary</i>. Only one output format can be used at a time.</p> <h2>EXAMPLES</h2>
<p>•Has the program interpret the returned buffer and display the known fields in a human readable format:</p> <pre># nvme wdc id-ctrl /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
