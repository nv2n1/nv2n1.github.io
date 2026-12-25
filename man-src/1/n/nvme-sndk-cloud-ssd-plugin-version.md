---
title: "nvme-sndk-cloud-SSD-plugin-version(1)"
name: "nvme-sndk-cloud-ssd-plugin-version"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-cloud-ssd-plugin-version/"
description: "nvme-sndk-cloud-SSD-plugin-version – Display sndk plugin Cloud SSD Plugin Version"
---

<p>nvme-sndk-cloud-SSD-plugin-version – Display sndk plugin Cloud SSD Plugin Version</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk cloud-SSD-plugin-version &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, this command displays the current Cloud SSD Plugin Version (if supported by the device).</p>
<p>The &lt;device&gt; parameter is mandatory NVMe character device (ex: /dev/nvme0).</p>
<p>On success it returns 0, error code otherwise.</p> <h2>EXAMPLES</h2>
<p>•Displays the cloud ssd plugin version for the device:</p> <pre># nvme sndk cloud-SSD-plugin-version /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
