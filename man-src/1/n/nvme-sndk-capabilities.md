---
title: "nvme-sndk-capabilities(1)"
name: "nvme-sndk-capabilities"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-capabilities/"
description: "nvme-sndk-capabilities – Display sndk device command capabilities"
---

<p>nvme-sndk-capabilities – Display sndk device command capabilities</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk capabilities &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, displays list of commands and support status.</p>
<p>The &lt;device&gt; parameter is mandatory NVMe character device (ex: /dev/nvme0).</p>
<p>On success it returns 0, error code otherwise.</p> <h2>EXAMPLES</h2>
<p>•Displays the capabilities for the device:</p> <pre># nvme sndk capabilities /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
