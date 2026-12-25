---
title: "nvme-ocp-error-recovery-log(1)"
name: "nvme-ocp-error-recovery-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-ocp-error-recovery-log/"
description: "nvme-ocp-error-recovery-log – Retrieves OCP Error Recovery Log Page"
---

<p>nvme-ocp-error-recovery-log – Retrieves OCP Error Recovery Log Page</p> <h2>SYNOPSIS</h2>
<pre><code>nvme ocp error-recovery-log &lt;device&gt; [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, retrieves OCP Error Recovery Log Page</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or block device (ex: /dev/nvme0n1).</p>
<p>This will only work on OCP compliant devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i> or <i>json</i> or <i>binary</i>. Only one output format can be used at a time. The default is normal.</p> <h2>EXAMPLES</h2>
<p>•Has the program issue a error-recovery-log command to retrieve the 0xC1 log page.</p> <pre># nvme ocp error-recovery-log /dev/nvme0 -o normal</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
