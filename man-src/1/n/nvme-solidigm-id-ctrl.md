---
title: "nvme-solidigm-id-ctrl(1)"
name: "nvme-solidigm-id-ctrl"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-solidigm-id-ctrl/"
description: "nvme-solidigm-id-ctrl – Send NVMe Identify Controller, return result and structure"
---

<p>nvme-solidigm-id-ctrl – Send NVMe Identify Controller, return result and structure</p> <h2>SYNOPSIS</h2>
<pre><code>nvme solidigm id-ctrl &lt;device&gt; [--raw-binary | -b] [--vendor-specific | -V]
                              [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--human-readable | -H]
                              [--verbose | -v] [--timeout=&lt;seconds&gt; | -t &lt;seconds&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This command is a Solidigm-specific extension of the NVMe Identify Controller command. It sends an NVMe Identify Controller command to the specified device and provides the result and returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or a namespace block device (ex: /dev/nvme0n1).</p>
<p>This command includes all options available in the generic nvme id-ctrl command, including: - --raw-binary or -b - --vendor-specific or -V - --output-format=&lt;fmt&gt; or -o &lt;fmt&gt; - --human-readable or -H - --verbose or -v - --timeout=&lt;seconds&gt; or -t &lt;seconds&gt;</p>
<p>For detailed usage and options, please refer to the documentation for <i>nvme id-ctrl</i>.</p> <h2>EXAMPLES</h2>
<p>•Send the Identify Controller command and interpret the output:</p> <pre># nvme solidigm id-ctrl /dev/nvme0</pre> 
<p>•Print the raw output to stdout:</p> <pre># nvme solidigm id-ctrl /dev/nvme0 --raw-binary</pre> 
<p>•Print the output in JSON format:</p> <pre># nvme solidigm id-ctrl /dev/nvme0 -o json</pre> 
<p>•Display the vendor-specific fields:</p> <pre># nvme solidigm id-ctrl /dev/nvme0 --vendor-specific
# nvme solidigm id-ctrl /dev/nvme0 -V</pre> 
<p>•Use human-readable output:</p> <pre># nvme solidigm id-ctrl /dev/nvme0 --human-readable
# nvme solidigm id-ctrl /dev/nvme0 -H</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-nvme-id-ctrl/">nvme-id-ctrl</a>(1)</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
