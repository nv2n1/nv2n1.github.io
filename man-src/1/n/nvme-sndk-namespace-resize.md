---
title: "nvme-sndk-namespace-resize(1)"
name: "nvme-sndk-namespace-resize"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-namespace-resize/"
description: "nvme-sndk-namespace-resize – Resizes the device's namespace."
---

<p>nvme-sndk-namespace-resize – Resizes the device's namespace.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk namespace-resize &lt;device&gt; [--nsid=&lt;NAMESPACE ID&gt;, -n &lt;NAMSPACE ID&gt;]
                        [--op_option=&lt;OP OPTION&gt;, -o &lt;OP OPTION&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends the sndk Vendor Specific Command that modifies the namespace size reported the device.</p>
<p>The &lt;device&gt; parameter is mandatory NVMe character device (ex: /dev/nvme0).</p>
<p>This will only work on Sandisk devices supporting this feature. Results for any other device are undefined.</p> <h2>OPTIONS</h2>
<p>-n &lt;NAMESPACE ID&gt;, --namespace-id=&lt;NAMESPACE_ID&gt;</p>
<p>Namespace ID; ID of the namespace to resize</p>
<p>-o &lt;OP OPTION&gt;, --op-option=&lt;OP OPTION&gt;</p>
<p>Overprovisioning Option; defaults to 0xF Valid Values: 0x1 - 7% of Original TNVMCAP reported value 0x2 - 28% of Original TNVMCAP reported value 0x3 - 50% of Original TNVMCAP reported value 0xF - 0% of Original TNVMCAP reported value (original config) All other values - reserved</p> <h2>EXAMPLES</h2>
<p>•Resizes namespace 1 to 50% of the original TNVMCAP reported value:</p> <pre># nvme sndk namespace-resize /dev/nvme0 -n 1 -o 3</pre> 
<p>•Resizes namespace 2 to 7% of the original TNVMCAP reported value:</p> <pre># nvme sndk namespace-resize /dev/nvme0 --namespace-id=2 --op-option=1</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
