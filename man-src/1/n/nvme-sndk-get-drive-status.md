---
title: "nvme-sndk-get-drive-status(1)"
name: "nvme-sndk-get-drive-status"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-get-drive-status/"
description: "nvme-sndk-get-drive-status – Send the NVMe sndk get-drive-status command, return result"
---

<p>nvme-sndk-get-drive-status – Send the NVMe sndk get-drive-status command, return result</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk get-drive-status &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, send the unique sndk get-drive-status command and provide the additional drive status information.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0).</p>
<p>This will only work on Sandisk devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OUTPUT EXPLANATION</h2>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Field</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;"><b>Percent Life Used.</b></td> <td style="vertical-align: top;">The percentage of drive function used.</td> </tr> <tr> <td style="vertical-align: top;"><b>EOL (End of Life) Status</b></td> <td style="vertical-align: top;">The 3 possible states are : Normal, Read Only, or End of Life.</td> </tr> <tr> <td style="vertical-align: top;"><b>Assert Dump Status</b></td> <td style="vertical-align: top;">The 2 possible states are : Present or Not Present.</td> </tr> <tr> <td style="vertical-align: top;"><b>Thermal Throttling Status</b></td> <td style="vertical-align: top;">The 3 possible states are : Off, On, or Unavailable.</td> </tr> <tr> <td style="vertical-align: top;"><b>Format Corrupt Reason</b></td> <td style="vertical-align: top;">The 3 possible states are : Not Corrupted, Corrupt due to FW Assert, or Corrupt for Unknown Reason.</td> </tr>
</table>
 <h2>EXAMPLES</h2>
<p>•Has the program issue sndk get-drive-status command :</p> <pre># nvme sndk get-drive-status /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
