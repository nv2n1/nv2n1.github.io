---

title: "nvme-show-regs(1)"
name: "nvme-show-regs"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-show-regs/"
description: "nvme-show-regs – Reads and shows the defined NVMe controller registers for NVMe over PCIe or the controller properties for NVMe over Fabrics."
---

<p>nvme-show-regs – Reads and shows the defined NVMe controller registers for NVMe over PCIe or the controller properties for NVMe over Fabrics.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme show-regs &lt;device&gt; [--human-readable | -H]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe over PCIe device given, sends an identify namespace command and provides the result and returned structure. For the NVMe over Fabrics device given, sends a fabric command and provides the result and returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and must be the nvme admin character device (ex: /dev/nvme0). For NVMe over PCIe, the program uses knowledge of the sysfs layout to map the device to the pci resource stored there and mmaps the memory to get access to the registers. For NVMe over Fabrics, the programs sends a fabric command to get the properties of the target NVMe controller. Only the supported properties are displayed.</p> <h2>OPTIONS</h2>
<p>-H, --human-readable</p>
<p>Display registers or supported properties in human readable format.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>•Show the NVMe over PCIe controller registers or the NVMe over Fabric controller properties in a binary format:</p> <pre># nvme show-regs /dev/nvme0 -o binary</pre> 
<p>•Show the NVMe over PCIe controller registers or the NVMe over Fabric controller properties in a human readable format:</p> <pre># nvme show-regs /dev/nvme0 -H</pre> 
<p>•Show the NVMe over PCIe controller registers or NVMe-oF controller properties in a json format:</p> <pre># nvme show-regs /dev/nvme0 -o json</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
