---
title: "nvme-virtium-show-identify(1)"
name: "nvme-virtium-show-identify"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-virtium-show-identify/"
description: "nvme-virtium-show-identify – Show a complete detail of identify device information in json format."
---

<p>nvme-virtium-show-identify – Show a complete detail of identify device information in json format.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme virtium show-identify &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This command prints complete detail of the identify device information. The details include settings and description of each feature. The descriptions are based on NVM Express Revision 1.3c specification.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the command prints identify device in human readable format.</p> <h2>OPTIONS</h2>
<p>none</p> <h2>EXAMPLES</h2>
<p>•Show Identify Device:</p> <pre># nvme virtium show-identify /dev/nvme0n1</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
