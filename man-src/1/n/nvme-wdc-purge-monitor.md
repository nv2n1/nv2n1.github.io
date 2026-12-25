---
title: "nvme-wdc-purge-monitor(1)"
name: "nvme-wdc-purge-monitor"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-wdc-purge-monitor/"
description: "nvme-wdc-purge-monitor – Send NVMe WDC Purge-Monitor Vendor Unique Command, return result"
---

<p>nvme-wdc-purge-monitor – Send NVMe WDC Purge-Monitor Vendor Unique Command, return result</p> <h2>SYNOPSIS</h2>
<pre><code>nvme wdc purge-monitor &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, send a Vendor Unique WDC Purge-Monitor command and provide the status of the purge command.</p>
<p>Expected status and description :-</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Status Code</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">0x00</td> <td style="vertical-align: top;">Purge State Idle.</td> </tr> <tr> <td style="vertical-align: top;">0x01</td> <td style="vertical-align: top;">Purge State Done.</td> </tr> <tr> <td style="vertical-align: top;">0x02</td> <td style="vertical-align: top;">Purge State Busy.</td> </tr> <tr> <td style="vertical-align: top;">0x03</td> <td style="vertical-align: top;">Purge State Error : Purge operation resulted in error, power cycle required.</td> </tr> <tr> <td style="vertical-align: top;">0x04</td> <td style="vertical-align: top;">Purge State Error : Purge operation interrupted by power cycle or reset.</td> </tr>
</table>

<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>This will only work on WDC devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>No options yet.</p> <h2>EXAMPLES</h2>
<p>•Has the program issue WDC Purge-Monitor Vendor Unique Command :</p> <pre># nvme wdc purge-monitor /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
