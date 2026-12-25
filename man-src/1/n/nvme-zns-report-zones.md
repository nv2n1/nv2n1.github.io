---
title: "nvme-zns-report-zones(1)"
name: "nvme-zns-report-zones"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-zns-report-zones/"
description: "nvme-zns-report-zones – Retrieve and display the Report Zones data structure"
---

<p>nvme-zns-report-zones – Retrieve and display the Report Zones data structure</p> <h2>SYNOPSIS</h2>
<pre><code>nvme zns report-zones &lt;device&gt; [--namespace-id=&lt;NUM&gt; | -n &lt;NUM&gt;]
                                 [--start-lba=&lt;IONUM&gt; | -s &lt;IONUM&gt;]
                                 [--descs=&lt;NUM&gt; | -d &lt;NUM&gt;]
                                 [--state=&lt;NUM&gt; | -S &lt;NUM&gt;]
                                 [--extended | -e]
                                 [--partial | -p]
                                 [--verbose | -v]
                                 [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends the Zone Management Receive command with the Zone Receive Action set to either Report Zones or Extended Report Zones, depending on the <i>extended</i> option.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the data structure returned by the device will be decoded and displayed in one of several ways.</p> <h2>OPTIONS</h2>
<p>-n &lt;NUM&gt;, --namespace-id=&lt;NUM&gt;</p>
<p>Use the provided namespace id for the command. If not provided, the namespace id of the block device will be used. If the command is issued to a non-block device, the parameter is required.</p>
<p>-s &lt;lba&gt;, --start-lba=&lt;lba&gt;</p>
<p>The starting LBA of the zone to begin the report</p>
<p>-d &lt;NUM&gt;, --descs=&lt;NUM&gt;</p>
<p>The number of descriptors to request in the report.</p>
<p>-S &lt;NUM&gt;, --state=&lt;NUM&gt;</p>
<p>The state of zones to request in the report. Known values include:</p><table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Value</td> <td style="vertical-align: top;">Definition</td> </tr> <tr> <td style="vertical-align: top;">0</td> <td style="vertical-align: top;">List all zones (default)</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">Empty State</td> </tr> <tr> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Implicitly Opened State</td> </tr> <tr> <td style="vertical-align: top;">3</td> <td style="vertical-align: top;">Explicitly Opened State</td> </tr> <tr> <td style="vertical-align: top;">4</td> <td style="vertical-align: top;">Closed State</td> </tr> <tr> <td style="vertical-align: top;">5</td> <td style="vertical-align: top;">Full State</td> </tr> <tr> <td style="vertical-align: top;">6</td> <td style="vertical-align: top;">Read Only State</td> </tr> <tr> <td style="vertical-align: top;">7</td> <td style="vertical-align: top;">Offline State</td> </tr>
</table>
 <p>-e, --extended</p>
<p>Request to use the Extended Report Zones option. The extended data is not decoded.</p>
<p>-p, --partial</p>
<p>If set, the device will return the number of zones that match the state rather than the number of zones returned in the report.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i>, or <i>binary</i>. Only one output format can be used at a time.</p> <h2>EXAMPLES</h2>
<p>•Has the program interpret the report for 16 zones, and display the known fields in a human readable format:</p> <pre># nvme zns report-zones /dev/nvme0 -n 1 -d 16</pre> 
<p>•Show the output in json format with extra details</p> <pre># nvme zns report-zones /dev/nvme0 -n 1 -d 16 -o json</pre> <h2>NVME</h2>
<p>Part of nvme-cli</p>
