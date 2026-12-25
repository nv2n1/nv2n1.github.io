---
title: "nvme-fw-commit(1)"
name: "nvme-fw-commit"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-fw-commit/"
description: "nvme-fw-commit – Used to verify and commit a firmware image."
---

<p>nvme-fw-commit – Used to verify and commit a firmware image.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme fw-commit &lt;device&gt; [--slot=&lt;slot&gt; | -s &lt;slot&gt;]
                        [--action=&lt;action&gt; | -a &lt;action&gt;]
                        [--bpid=&lt;boot-partid&gt; | -b &lt;boot-partid&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, send an nvme Firmware Commit admin command and provides the results.</p>
<p>The Firmware Commit command is used to verify that a valid firmware image has been downloaded and to commit that revision to a specific firmware slot. The host may select the firmware image to commit on the next controller reset (CC.EN transitions from ‘1’ to ‘0’, a PCI function level reset, and/or other Controller or NVM Subsystem Reset) as part of this command. The currently executing firmware revision may be determined from the Firmware Revision field of the Identify Controller data structure as indicated in the Firmware Slot Information log page.</p>
<p>No further action is automatically taken to reset the device, which is usually required to complete the activation process. If your kernel and driver are recent enough, you can commit the firmware by issuing a reset through Linux sysfs, for example:</p>
 <pre> # echo 1 &gt; /sys/class/nvme/nvme0/device/reset</pre> <p>If your kernel is not recent enough, you will need to remove and add the device some other way.</p> <h2>OPTIONS</h2>
<p>-a &lt;action&gt;, --action=&lt;action&gt;</p>
<p>Commit Action: This field specifies the action that is taken on the image downloaded with the Firmware Image Download command or on a previously downloaded and placed image.</p><table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Value</td> <td style="vertical-align: top;">Definition</td> </tr> <tr> <td style="vertical-align: top;">0</td> <td style="vertical-align: top;">Downloaded image replaces the image indicated by the Firmware Slot field. This image is not activated.</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">Downloaded image replaces the image indicated by the Firmware Slot field. This image is activated at the next reset.</td> </tr> <tr> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">The image indicated by the Firmware Slot field is activated at the next reset.</td> </tr> <tr> <td style="vertical-align: top;">3</td> <td style="vertical-align: top;">The image specified by the Firmware Slot field is requested to be activated immediately without reset.</td> </tr> <tr> <td style="vertical-align: top;">6</td> <td style="vertical-align: top;">Downloaded image replaces the Boot Partition specified by the Boot Partition ID field.</td> </tr> <tr> <td style="vertical-align: top;">7</td> <td style="vertical-align: top;">Mark the Boot Partition specified in the BPID field as active and update BPINFO.ABPID.</td> </tr>
</table>
 <p>-s &lt;slot&gt;, --slot=&lt;slot&gt;</p>
<p>Firmware Slot: Specifies the firmware slot that shall be used for the Commit Action, if applicable. If the value specified is 0h, then the controller shall choose the firmware slot (slot 1 – 7) to use for the operation.</p>
<p>--bpid=&lt;boot-partid&gt;, -b &lt;boot-partid&gt;</p>
<p>Specifies the Boot partition that shall be used for the Commit Action, if applicable (default: 0)</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>•commit the last downloaded fw to slot 1.</p> <pre># nvme fw-commit /dev/nvme0 --slot=1 --action=2</pre> <h2>ALIAS</h2>
<p>fw-activate</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
