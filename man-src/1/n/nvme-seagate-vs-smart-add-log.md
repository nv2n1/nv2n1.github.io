---
title: "nvme-seagate-vs-smart-add-log(1)"
name: "nvme-seagate-vs-smart-add-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-seagate-vs-smart-add-log/"
description: "nvme-seagate-vs-smart-add-log – Retrieve Seagate vendor specific extended-SMART Information"
---

<p>nvme-seagate-vs-smart-add-log – Retrieve Seagate vendor specific extended-SMART Information</p> <h2>SYNOPSIS</h2>
<pre><code>nvme seagate vs-smart-add-log &lt;device&gt; [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends the Seagate vendor log request and either saves the result to a file or dumps the content to stdout.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>The log contents may be associated with the controller, in which case the namespace parameter is ignored.</p>
<p>Two logs exist, page 0xC4 (Extended SMART log page) and page 0xCF (DRAM Supercap SMART log page)</p>
<p>This command will only work on Seagate devices supporting this feature. Not all commands work across all product families.</p> <h2>OPTIONS</h2>
<p>-l &lt;NUM&gt;, --log=&lt;NUM&gt;</p>
<p>Log number, page 0xC4 (Extended SMART log page) and page 0xCF (DRAM Supercap SMART log page)</p>
<p>-n &lt;NUM&gt;, --namespace-id=&lt;NUM&gt;</p>
<p>Namespace number</p>
<p>-o &lt;FILE&gt;, --output-file=&lt;FILE&gt;</p>
<p>Output in binary format. Defaults to text-formatted dump to stdout</p> <h2>EXAMPLES</h2>
<p>Get the vendor specific extended SMART information for the specified device.</p>
 <pre># nvme seagate vs-smart-add-log /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
