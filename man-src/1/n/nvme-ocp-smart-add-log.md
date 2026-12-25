---
title: "nvme-ocp-smart-add-log(1)"
name: "nvme-ocp-smart-add-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-ocp-smart-add-log/"
description: "nvme-ocp-smart-add-log – Retrieves Extended SMART information of given OCP compliant device"
---

<p>nvme-ocp-smart-add-log – Retrieves Extended SMART information of given OCP compliant device</p> <h2>SYNOPSIS</h2>
<pre><code>nvme ocp smart-add-log &lt;device&gt; [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--output-format-version=&lt;version&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, send a smart-add-log command and provide the additional smart log.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or block device (ex: /dev/nvme0n1).</p>
<p>This will only work on OCP compliant devices supporting this feature. Results for any other device are undefined.</p>
<p>EXPERIMENTAL. The --output-format-version can be set to 2 to generate field names for the outputs that are easier to process via scripts. Note this is experimental and the field names are subject to change.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i> or <i>json</i>. Only one output format can be used at a time. The default is normal.</p>
<p>--output-format-version=&lt;version&gt;</p>
<p>Set the field labels in the reporting format to either <i>1</i> (the original) or <i>2</i>. The default is 1. Note this is experimental.</p> <h2>EXAMPLES</h2>
<p>•Has the program issue a smart-add-log command to retrieve the 0xC0 log page.</p> <pre># nvme ocp smart-add-log /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
