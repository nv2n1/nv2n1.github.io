---
title: "nvme-ocp-latency-monitor-log(1)"
name: "nvme-ocp-latency-monitor-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-ocp-latency-monitor-log/"
description: "nvme-ocp-latency-monitor-log – Display latency monitor log page data in human readable format"
---

<p>nvme-ocp-latency-monitor-log – Display latency monitor log page data in human readable format</p> <h2>SYNOPSIS</h2>
<pre><code>nvme ocp latency-monitor-log &lt;device&gt; [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, latency monitor log page data.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or block device (ex: /dev/nvme0n1).</p>
<p>This will only work on OCP compliant devices supporting this log page. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i> or <i>json</i>. Only one output format can be used at a time. The default is normal.</p> <h2>EXAMPLES</h2>
<p>•Displays the get latency monitor log for the device:</p> <pre># nvme ocp latency-monitor-log /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
