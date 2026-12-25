---
title: "nvme-id-iocs(1)"
name: "nvme-id-iocs"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-id-iocs/"
description: "nvme-id-iocs – Send NVMe Identify I/O Command Set, return result and structure"
---

<p>nvme-id-iocs – Send NVMe Identify I/O Command Set, return result and structure</p> <h2>SYNOPSIS</h2>
<pre><code>nvme id-iocs &lt;device&gt; [--controller-id=&lt;cntid&gt; | -c &lt;cntid&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, send an identify command and return the Identify I/O Command Set data structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-c &lt;cntid&gt;, --controller-id=&lt;cntid&gt;</p>
<p>Retrieve the identify I/O Command set data structure for the given cntid. If this value is not given, cntid will be 0xffff.</p>
<p>-H, --human-readable</p>
<p>This option will parse and format many of the bit fields into human-readable formats.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Have the program interpret the returned buffer and display the known fields in a human readable format:</p> <pre># nvme id-iocs /dev/nvme0</pre> 
<p>•show the fields in human readable format</p> <pre># nvme id-iocs /dev/nvme0 -H</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
