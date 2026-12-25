---
title: "nvme-sndk-vs-telemetry-controller-option(1)"
name: "nvme-sndk-vs-telemetry-controller-option"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-vs-telemetry-controller-option/"
description: "nvme-sndk-vs-telemetry-controller-option – Disable/Enable the controller initiated option of the telemetry log page."
---

<p>nvme-sndk-vs-telemetry-controller-option – Disable/Enable the controller initiated option of the telemetry log page.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk vs-telemetry-controller-option &lt;device&gt;
                        [--disable, -d] [--enable, -e] [--status, -s]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends the sndk Vendor Specific set feature command to disable, enable or get current status the controller initiated option of the telemetry log page.</p>
<p>The &lt;device&gt; parameter is mandatory NVMe character device (ex: /dev/nvme0).</p>
<p>This will only work on Sandisk devices supporting this feature. Results for any other device are undefined.</p> <h2>OPTIONS</h2>
<p>-d, --disable</p>
<p>Disables the controller initiated option of the telemetry log page.</p>
<p>-e, --enable</p>
<p>Enables the controller initiated option of the telemetry log page.</p>
<p>-s, --status</p>
<p>Returns the current status (enabled or disabled) of the controller initiated option of the telemetry log page.</p> <h2>EXAMPLES</h2>
<p>•Disables the controller initiated option of the telemetry log page:</p> <pre># nvme sndk vs-telemetry-controller-option /dev/nvme0 --disable
# nvme sndk vs-telemetry-controller-option /dev/nvme0 -d</pre> 
<p>•Enables the controller initiated option of the telemetry log page:</p> <pre># nvme sndk vs-telemetry-controller-option /dev/nvme0 --enable
# nvme sndk vs-telemetry-controller-option /dev/nvme0 -e</pre> 
<p>•Gets the current status (enabled or disabled) of the controller initiated option of the telemetry log page:</p> <pre># nvme sndk vs-telemetry-controller-option /dev/nvme0 --status
# nvme sndk vs-telemetry-controller-option /dev/nvme0 -s</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
