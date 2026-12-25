---
title: "nvme-ocp-unsupported-reqs-log(1)"
name: "nvme-ocp-unsupported-reqs-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-ocp-unsupported-reqs-log/"
description: "nvme-ocp-unsupported-reqs-log – Retrieves unsupported requirements log page of given OCP compliant device"
---

<p>nvme-ocp-unsupported-reqs-log – Retrieves unsupported requirements log page of given OCP compliant device</p> <h2>SYNOPSIS</h2>
<pre><code>nvme ocp unsupported-reqs-log &lt;device&gt; [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, send a unsupported-reqs-log command and provide the unsupported requirements log page.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or block device (ex: /dev/nvme0n1).</p>
<p>This will only work on OCP compliant devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>This option will set the reporting format to normal, json, or binary. Only one output format can be used at a time.</p> <h2>EXAMPLES</h2>
<p>•Has the program issue a unsupported-reqs-log command to retrieve the 0xC5 log page.</p> <pre># nvme ocp unsupported-reqs-log /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
