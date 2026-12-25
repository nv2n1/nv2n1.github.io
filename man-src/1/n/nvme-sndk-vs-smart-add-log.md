---
title: "nvme-sndk-vs-smart-add-log(1)"
name: "nvme-sndk-vs-smart-add-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-vs-smart-add-log/"
description: "nvme-sndk-vs-smart-add-log – Send NVMe sndk vs-smart-add-log Vendor Unique Command, return result"
---

<p>nvme-sndk-vs-smart-add-log – Send NVMe sndk vs-smart-add-log Vendor Unique Command, return result</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk vs-smart-add-log &lt;device&gt; [--interval=&lt;NUM&gt;, -i &lt;NUM&gt;]
                        [--output-format=&lt;normal|json&gt; -o &lt;normal|json&gt;]
                        [--log-page-version=&lt;NUM&gt;, -l &lt;NUM&gt;]
                        [--log-page-mask=&lt;LIST&gt;, -p &lt;LIST&gt;]
                        [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, send a Vendor Unique sndk vs-smart-add-log command and provide the additional smart log.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or block device (ex: /dev/nvme0n1).</p>
<p>This will only work on Sandisk devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-i &lt;NUM&gt;, --interval=&lt;NUM&gt;</p>
<p>Return the statistics from specific interval, defaults to 14. This parameter is only valid for the 0xC1 log page and ignored for all other log pages.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, or <i>json</i>. Only one output format can be used at a time. Default is normal.</p>
<p>-l &lt;NUM&gt;, --log-page-version=&lt;NUM&gt;</p>
<p>Log Page Version: 0 = vendor, 1 = sndk. This parameter is only valid for the 0xC0 log page and ignored for all other log pages.</p>
<p>-p &lt;LIST&gt;, --log-page-mask=&lt;LIST&gt;</p>
<p>Supply a comma separated list of desired log pages to display. The possible values are 0xc0, 0xc1, 0xca, 0xd0. Note: Not all pages are supported on all drives. The default is to display all supported log pages.</p>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Sets the command’s nsid value to the given nsid. Defaults to 0xffffffff if not given. This option may not affect anything depending on the log page, which may or may not be specific to a namespace.</p>
<p>Valid Interval values and description :-</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Value</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;"><b>1</b></td> <td style="vertical-align: top;">Most recent five (5) minute accumulated set.</td> </tr> <tr> <td style="vertical-align: top;"><b>2-12</b></td> <td style="vertical-align: top;">Previous five (5) minute accumulated sets.</td> </tr> <tr> <td style="vertical-align: top;"><b>13</b></td> <td style="vertical-align: top;">The accumulated total of sets 1 through 12 that contain the previous hour of accumulated statistics.</td> </tr> <tr> <td style="vertical-align: top;"><b>14</b></td> <td style="vertical-align: top;">The statistical set accumulated since power-up.</td> </tr> <tr> <td style="vertical-align: top;"><b>15</b></td> <td style="vertical-align: top;">The statistical set accumulated during the entire lifetime of the device.</td> </tr>
</table>
 <h2>EXAMPLES</h2>
<p>•Has the program issue sndk vs-smart-add-log Vendor Unique Command with default interval (14) :</p> <pre># nvme sndk vs-smart-add-log /dev/nvme0</pre> 
<p>•Has the program issue sndk vs-smart-add-log Vendor Unique Command for just the 0xCA log page :</p> <pre># nvme sndk vs-smart-add-log /dev/nvme0 -p 0xCA</pre> 
<p>•Has the program issue sndk vs-smart-add-log Vendor Unique Command for 0xC0 and 0xCA log pages :</p> <pre># nvme sndk vs-smart-add-log /dev/nvme0 -p 0xCA,0xC0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
