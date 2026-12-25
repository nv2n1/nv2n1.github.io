---
title: "nvme-boot-part-log(1)"
name: "nvme-boot-part-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-boot-part-log/"
description: "nvme-boot-part-log – Retrieves a Boot Partition log page from an NVMe device"
---

<p>nvme-boot-part-log – Retrieves a Boot Partition log page from an NVMe device</p> <h2>SYNOPSIS</h2>
<pre><code>nvme boot-part-log &lt;device&gt; [--lsp=&lt;field&gt; | -s &lt;field&gt;]
                        [--output-file=&lt;file&gt; | -f &lt;file&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves an Boot Partition log page from an NVMe device and provides the returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the returned log structure will be in raw binary format <i>only</i> with --output-file option which is mandatory.</p> <h2>OPTIONS</h2>
<p>-s &lt;field&gt;, --lsp=&lt;field&gt;</p>
<p>The log specified field of LID.</p>
<p>-f &lt;file&gt;, --output-file=&lt;file&gt;</p>
<p>File name to which raw binary data will be saved to.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Retrieve Boot Partition data to boot_part_log.bin</p> <pre># nvme boot-part-log /dev/nvme0 --output-file=boot_part_log.bin</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
