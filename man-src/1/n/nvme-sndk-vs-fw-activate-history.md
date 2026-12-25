---
title: "nvme-sndk-vs-fw-activate-history(1)"
name: "nvme-sndk-vs-fw-activate-history"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-vs-fw-activate-history/"
description: "nvme-sndk-vs-fw-activate-history – Execute NVMe sndk vs-fw-activate-history Vendor Unique Command, return result"
---

<p>nvme-sndk-vs-fw-activate-history – Execute NVMe sndk vs-fw-activate-history Vendor Unique Command, return result</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk vs-fw-activate-history &lt;device&gt; [--output-format=&lt;normal|json&gt; -o &lt;normal|json&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, read a Vendor Unique sndk log page that returns the firmware activation history.</p>
<p>The &lt;device&gt; parameter is mandatory and must be the NVMe character device (ex: /dev/nvme0).</p>
<p>This will only work on Sandisk devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, or <i>json</i>. Only one output format can be used at a time. Default is normal.</p> <h2>FIRMWARE ACTIVATE HISTORY LOG PAGE DATA OUTPUT EXPLANATION</h2>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Field</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;"><b>Entry Number</b></td> <td style="vertical-align: top;">The number of fw activate entry. The most recent 20 entries will be displayed.</td> </tr> <tr> <td style="vertical-align: top;"><b>Power on Hour</b></td> <td style="vertical-align: top;">The time since the power on in hours:minutes:seconds.</td> </tr> <tr> <td style="vertical-align: top;"><b>Power Cycle Count</b></td> <td style="vertical-align: top;">The power cycle count that the firmware activation occurred.</td> </tr> <tr> <td style="vertical-align: top;"><b>Current Firmware</b></td> <td style="vertical-align: top;">The firmware level currently running on the SSD before the activation took place.</td> </tr> <tr> <td style="vertical-align: top;"><b>New Firmware</b></td> <td style="vertical-align: top;">The new firmware level running on the SSD after the activation took place.</td> </tr> <tr> <td style="vertical-align: top;"><b>Slot Number</b></td> <td style="vertical-align: top;">The slot that the firmware is being activated from.</td> </tr> <tr> <td style="vertical-align: top;"><b>Commit Action Type</b></td> <td style="vertical-align: top;">The commit action type associated with the firmware activation event</td> </tr> <tr> <td style="vertical-align: top;"><b>Result</b></td> <td style="vertical-align: top;">The result of the firmware activation event. The output shall be in the format: Pass or Failed + error code</td> </tr>
</table>
 <h2>EXAMPLES</h2>
<p>•Has the program issue sndk vs-fw-activate-history Vendor Unique Command :</p> <pre># nvme sndk vs-fw-activate-history /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
