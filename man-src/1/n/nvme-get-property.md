---
title: "nvme-get-property(1)"
name: "nvme-get-property"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-get-property/"
description: "nvme-get-property – Reads and shows the defined NVMe controller property for NVMe over Fabric"
---

<p>nvme-get-property – Reads and shows the defined NVMe controller property for NVMe over Fabric</p> <h2>SYNOPSIS</h2>
<pre><code>nvme get-property &lt;device&gt; [--offset=&lt;offset&gt; | -O &lt;offset&gt;]
                        [--human-readable | -H]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Reads and shows the defined NVMe controller property for NVMe over Fabric.</p> <h2>OPTIONS</h2>
<p>-O &lt;offset&gt;, --offset=&lt;offset&gt;</p>
<p>The offset of the property. One of CAP=0x0, VS=0x8, CC=0x14, CSTS=0x1c, NSSR=0x20</p>
<p>-H</p>
<p>--human-readable: Show the fields packed in the property</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>•The following will run the get-property command with offset 0</p> <pre># nvme get-property /dev/nvme0 --offset=0x0 --human-readable</pre> <h2>BUGS</h2>
<p>Currently the CAP value is truncated to 32 bits due to a limitation in the ioctl interface.</p>
<p>In a recent enough kernel, the 64 bit value is shown in kernel traces.</p>

<p>•First enable traces by this command</p> <pre># echo 1 &gt; /sys/kernel/debug/tracing/events/nvme/enable</pre> 
<p>•Then look for NVMe Fabrics command (0x7f) at trace</p> <pre>/sys/kernel/debug/tracing/trace</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
