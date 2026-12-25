---
title: "nvme-sndk-vs-temperature-stats(1)"
name: "nvme-sndk-vs-temperature-stats"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-vs-temperature-stats/"
description: "nvme-sndk-vs-temperature-stats – Display temperature-related statistics"
---

<p>nvme-sndk-vs-temperature-stats – Display temperature-related statistics</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk vs-temperature-stats &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, displays temperature statistics.</p>
<p>The &lt;device&gt; parameter is mandatory NVMe character device (ex: /dev/nvme0).</p>
<p>This will only work on Sandisk devices supporting this feature. Results for any other device are undefined.</p>
<p>Expected status and description :-</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Statistic</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">The current composite temperature</td> <td style="vertical-align: top;">device temperature</td> </tr> <tr> <td style="vertical-align: top;">Warning Composite TEMPerature threshold</td> <td style="vertical-align: top;">temp of overheating</td> </tr> <tr> <td style="vertical-align: top;">Critical Composite TEMPerature threshold</td> <td style="vertical-align: top;">temp of critical overheating</td> </tr> <tr> <td style="vertical-align: top;">Device Initiated Thermal Throttling support status</td> <td style="vertical-align: top;">0 = unsupported, 1 = supported</td> </tr> <tr> <td style="vertical-align: top;">Host Controlled Thermal Management support</td> <td style="vertical-align: top;">0 = unsupported, 1 = supported</td> </tr> <tr> <td style="vertical-align: top;">Thermal Management Temperature 1 (Light throttle)</td> <td style="vertical-align: top;">temp to start light throttle</td> </tr> <tr> <td style="vertical-align: top;">Thermal Management Temperature 1 Transition Counter</td> <td style="vertical-align: top;"># times switched into light throttle</td> </tr> <tr> <td style="vertical-align: top;">Thermal Management Temperature 1 Total Time</td> <td style="vertical-align: top;"># seconds spent in light throttle</td> </tr> <tr> <td style="vertical-align: top;">Thermal Management Temperature 2 (Heavy throttle)</td> <td style="vertical-align: top;">temp to start heavy throttle</td> </tr> <tr> <td style="vertical-align: top;">Thermal Management Temperature 2 Transition Counter</td> <td style="vertical-align: top;"># times switched into heavy throttle</td> </tr> <tr> <td style="vertical-align: top;">Thermal Management Temperature 2 Total Time</td> <td style="vertical-align: top;"># seconds spent in heavy throttle</td> </tr> <tr> <td style="vertical-align: top;">Thermal Shutdown Threshold</td> <td style="vertical-align: top;">temp of device shutdown</td> </tr>
</table>

<p>On success it returns 0, error code otherwise.</p> <h2>EXAMPLES</h2>
<p>•Displays the temperature stats for the device:</p> <pre># nvme sndk vs-temperature-stats /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
