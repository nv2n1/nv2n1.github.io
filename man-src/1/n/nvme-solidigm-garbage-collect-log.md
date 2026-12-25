---
title: "nvme-solidigm-garbage-collect-log(1)"
name: "nvme-solidigm-garbage-collect-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-solidigm-garbage-collect-log/"
description: "nvme-solidigm-garbage-collect-log – Retrieve Garbage Collection Log"
---

<p>nvme-solidigm-garbage-collect-log – Retrieve Garbage Collection Log</p> <h2>SYNOPSIS</h2>
<pre><code>nvme solidigm garbage-collect-log &lt;device&gt; [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves and displays the Solidigm vendor-specific garbage collection log for the given NVMe device.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i>, or <i>binary</i>. Only one output format can be used at a time.</p> <h2>EXAMPLES</h2>
<p>•Retrieve and display the garbage collection log:</p> <pre># nvme solidigm garbage-collect-log /dev/nvme0</pre> 
<p>•Retrieve the garbage collection log in JSON format:</p> <pre># nvme solidigm garbage-collect-log /dev/nvme0 -o json</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
