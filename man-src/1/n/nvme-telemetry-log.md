---
title: "nvme-telemetry-log(1)"
name: "nvme-telemetry-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-telemetry-log/"
description: "nvme-telemetry-log – Retrieves a Telemetry Host-Initiated log page from an NVMe device"
---

<p>nvme-telemetry-log – Retrieves a Telemetry Host-Initiated log page from an NVMe device</p> <h2>SYNOPSIS</h2>
<pre><code>nvme telemetry-log &lt;device&gt; [--output-file=&lt;file&gt; | -O &lt;file&gt;]
                        [--host-generate=&lt;gen&gt; | -g &lt;gen&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves an Telemetry Host-Initiated log page from an NVMe device and provides the returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the returned log structure will be in raw binary format <i>only</i> with --output-file option which is mandatory.</p> <h2>OPTIONS</h2>
<p>-O &lt;file&gt;, --output-file=&lt;file&gt;</p>
<p>File name to which raw binary data will be saved to.</p>
<p>-g &lt;gen&gt;, --host-generate=&lt;gen&gt;</p>
<p>If set to 1, controller shall capture the Telemetry Host-Initiated data representing the internal state of the controller at the time the associated Get Log Page command is processed. If cleated to 0, controller shall <i>not</i> update this data.</p>
<p>-d &lt;da&gt;, --data-area=&lt;da&gt;</p>
<p>Retrieves the specific data area requested. Valid inputs are 1,2,3,4. If this option is not specified, the default value is 3, since data area 4 may not be supported.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Retrieve Telemetry Host-Initiated data to telemetry_log.bin</p> <pre># nvme telemetry-log /dev/nvme0 --output-file=telemetry_log.bin</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
