---
title: "nvme-micron-selective-download(1)"
name: "nvme-micron-selective-download"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-micron-selective-download/"
description: "nvme-micron-selective-download – Performs selective firmware download that allows user select which firmware binary to update for 9200 devices. This requires power cycle the update completes."
---

<p>nvme-micron-selective-download – Performs selective firmware download that allows user select which firmware binary to update for 9200 devices. This requires power cycle the update completes.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme micron selective-download &lt;device&gt; [--fw=&lt;FILE&gt;, -f &lt;FILE&gt;]
                        [--select=&lt;flag&gt;, -s &lt;flag&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This command uses micron vendor specific nvme commands to download given firmware image to the 9200 device to update selected or all portions of firmware image.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>This will only work on Micron devices devices of model number 9200. Support for new devices be added subsequently. Results for any other device are undefined.</p> <h2>OPTIONS</h2>
<p>-f &lt;FILE&gt;, --fw=&lt;FILE&gt;</p>
<p>name of the firmware image file</p>
<p>-s &lt;flag&gt;, --select=&lt;flag&gt;</p>
<p>flag that has following values</p>
<p>OOB</p>
<p>This updates the OOB and main firmware\n&quot;</p>
<p>EEP</p>
<p>This updates the eeprom and main firmware\n&quot;</p>
<p>ALL</p>
<p>This updates the eeprom, OOB, and main firmware&quot;;</p> <h2>EXAMPLES</h2>
<p>•Update OOB and main firmware</p> <pre># nvme micron selective-download /dev/nvme0 --fw=firmware_bin --select=OOB
# nvme micron selective-download /dev/nvme0 -f firmware_bin -s OOB</pre> 
<p>•Update OOB and main firmware</p> <pre># nvme micron selective-download /dev/nvme0 --fw=firmware_bin --select=EEP
# nvme micron selective-download /dev/nvme0 -f firmware_bin --s EEP</pre> 
<p>•Update eeprom, OOB and main firmware</p> <pre># nvme micron selective-download /dev/nvme0 --fw=firmware_bin --select=ALL
# nvme micron selective-download /dev/nvme0 -f firmware_bin --s ALL</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
