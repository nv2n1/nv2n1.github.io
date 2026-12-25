---
title: "nvme-sndk-get-error-recovery-log(1)"
name: "nvme-sndk-get-error-recovery-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-get-error-recovery-log/"
description: "nvme-sndk-get-error-recovery-log – Send NVMe sndk get-error-recovery-log plugin command, return parsed log output."
---

<p>nvme-sndk-get-error-recovery-log – Send NVMe sndk get-error-recovery-log plugin command, return parsed log output.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk get-error-recovery-log &lt;device&gt; [--output-format=&lt;normal|json&gt;
-o &lt;normal|json&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, send a sndk plugin get-error-recovery-log command and output the error recovery log data. The --output-format option will format the output as specified.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0).</p>
<p>This will only work on Sandisk devices supporting this log page. Results for any other device are undefined.</p>
<p>On success it returns the parsed error recovery log page data, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, or <i>json</i>. Only one output format can be used at a time. Default is normal.</p> <h2>EXAMPLES</h2>
<p>•Has the program issue sndk get-error-recovery-log plugin command :</p> <pre># nvme sndk get-error-recovery-log /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
