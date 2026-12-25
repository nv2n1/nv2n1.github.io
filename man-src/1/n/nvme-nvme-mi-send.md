---
title: "nvme-nvme-mi-send(1)"
name: "nvme-nvme-mi-send"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-nvme-mi-send/"
description: "nvme-nvme-mi-send – Send a NVMe-MI Send command to the specified device"
---

<p>nvme-nvme-mi-send – Send a NVMe-MI Send command to the specified device</p> <h2>SYNOPSIS</h2>
<pre><code>nvme nvme-mi-send &lt;device&gt; [--opcode=&lt;opcode&gt; | -O &lt;opcode&gt;]
                        [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]
                        [--data-len=&lt;data-len&gt; | -l &lt;data-len&gt;]
                        [--nmimt=&lt;nmimt&gt; | -m &lt;nmimt&gt;]
                        [--nmd0=&lt;nmd0&gt; | -0 &lt;nmd0&gt;] [--nmd1=&lt;nmd1&gt; | -1 &lt;nmd1&gt;]
                        [--input-file=&lt;file&gt; | -i &lt;file&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Send a NVMe-MI Send command to the specified device, return results.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or block device (ex: /dev/nvme0n1).</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-O &lt;opcode&gt;, --opcode=&lt;opcode&gt;</p>
<p>The NVMe-MI opcode to send to the device in the command Required argument as this param is mandatory.</p>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>The value for the ns-id in the command.</p>
<p>-l &lt;data-len&gt;, --data-len=&lt;data-len&gt;</p>
<p>The data length for the buffer used for this command.</p>
<p>-m &lt;nmimt&gt;, --nmimt=&lt;nmimt&gt;</p>
<p>The value for the NVMe-MI message type in the command.</p>
<p>-0 &lt;nmd0&gt;, --nmd0=&lt;nmd0&gt;</p>
<p>The value for the NVMe management request dword 0 in the command.</p>
<p>-1 &lt;nmd1&gt;, --nmd1=&lt;nmd1&gt;</p>
<p>The value for the NVMe management request dword 1 in the command.</p>
<p>-i &lt;file&gt;, --input-file=&lt;file&gt;</p>
<p>If the command is a data-out (write) command, use this file to fill the buffer sent to the device. If no file is given, assumed to use STDIN.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Has the program issue a nvme-mi-send to execute the VPD write.</p> <pre># nvme nvme-mi-send /dev/nvme0n1 -O 6 -m 1 -0 0 -1 0x100 -l 256 -i vpd.bin</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
