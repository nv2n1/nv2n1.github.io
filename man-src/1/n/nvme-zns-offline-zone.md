---
title: "nvme-zns-offline-zone(1)"
name: "nvme-zns-offline-zone"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-zns-offline-zone/"
description: "nvme-zns-offline-zone – Offlines one or all zones"
---

<p>nvme-zns-offline-zone – Offlines one or all zones</p> <h2>SYNOPSIS</h2>
<pre><code>nvme zns offline-zone &lt;device&gt; [--namespace-id=&lt;NUM&gt; | -n &lt;NUM&gt;]
                                                [--start-lba=&lt;LBA&gt; | -s &lt;LBA&gt;]
                                                [--select-all | -a]
                                                [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, issues the Zone Management Send command with the &quot;Offline Zone&quot; action. This will transition the zone to the offlined state.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-n &lt;NUM&gt;, --namespace-id=&lt;NUM&gt;</p>
<p>Use the provided namespace id for the command. If not provided, the namespace id of the block device will be used. If the command is issued to a non-block device, the parameter is required.</p>
<p>-s &lt;lba&gt;, --start-lba=&lt;lba&gt;</p>
<p>The starting LBA of the zone to offline.</p>
<p>-a, --select-all</p>
<p>Select all zones for this action</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>•Offline all zones on namespace 1:</p> <pre># nvme zns offline-zone /dev/nvme0 -a -n 1</pre> <h2>NVME</h2>
<p>Part of nvme-cli</p>
