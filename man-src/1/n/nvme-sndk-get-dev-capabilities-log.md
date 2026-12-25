---
title: "nvme-sndk-get-dev-capabilities-log(1)"
name: "nvme-sndk-get-dev-capabilities-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-get-dev-capabilities-log/"
description: "nvme-sndk-get-dev-capabilities-log – Send NVMe sndk get-dev-capabilities-log plugin command, return parsed log output"
---

<p>nvme-sndk-get-dev-capabilities-log – Send NVMe sndk get-dev-capabilities-log plugin command, return parsed log output</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk get-dev-capabilities-log &lt;device&gt; [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, send a sndk plugin get-dev-capabilities-log command and output the device capabilities log data. The --output-format option will format the output as specified.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0).</p>
<p>This will only work on Sandisk devices supporting this log page. Results for any other device are undefined.</p>
<p>On success it returns the parsed device capabilities log page data, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, or <i>json</i>. Only one output format can be used at a time. Default is normal.</p> <h2>EXAMPLES</h2>
<p>•Has the program issue sndk get-dev-capabilities-log plugin command :</p> <pre># nvme sndk get-dev-capabilities-log /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
