---
title: "nvme-micron-smart-add-log(1)"
name: "nvme-micron-smart-add-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-micron-smart-add-log/"
description: "nvme-micron-smart-add-log – Retrieves NAND statistics (2200 model drives) or Extended SMART information (OCP complaint models) of given micron device"
---

<p>nvme-micron-smart-add-log – Retrieves NAND statistics (2200 model drives) or Extended SMART information (OCP complaint models) of given micron device</p> <h2>SYNOPSIS</h2>
<pre><code>nvme micron vs-smart-add-log &lt;device&gt; -f &lt;json|normal&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This command prints NAND information (Total bytes written, Bad block count and Erase failures etc) for the given micron device if its of 2200 model controller. For OCP complaint controllers this command print extended SMART health data along with NAND information (if available)</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>The <i>-f</i> option controls the displayed output data format based on the option value. If the option value is <i>json</i> (which is enabled by default), output data is printed in JSON format. If option value is <i>normal</i> the output is displayed in non-JSON format.</p>
<p>This will only work on Micron devices devices of model numbers 54XX and OCP complaint controllers. Support for new devices may be added subsequently.</p> <h2>OPTIONS</h2>
<p>-f &lt;json|normal&gt;</p>
<p>Controls the format of displayed output.</p> <h2>EXAMPLES</h2>
<p>•Retrieve NAND/extended SMART data and display in json format</p> <pre># nvme micron vs-nand-stats /dev/nvme0
* Retrieve NAND/extended SMART data and display in non-json format
+</pre> <p># nvme micron vs-nand-stats /dev/nvme0 -f normal</p>
 <pre>NVME</pre> <p>Part of the nvme-user suite</p>
