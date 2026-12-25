---

title: "nvme-format(1)"
name: "nvme-format"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-format/"
description: "nvme-format – Format an NVMe device"
---

<p>nvme-format – Format an NVMe device</p> <h2>SYNOPSIS</h2>
<pre><code>nvme format &lt;device&gt; [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]
                        [--lbaf=&lt;lbaf&gt; | -l &lt;lbaf&gt;]
                        [--block-size=&lt;block size | -b &lt;block size&gt;]
                        [--ses=&lt;ses&gt; | -s &lt;ses&gt;] [--pil=&lt;pil&gt; | -p &lt;pil&gt;]
                        [--pi=&lt;pi&gt; | -i &lt;pi&gt;] [--ms=&lt;ms&gt; | -m &lt;ms&gt;]
                        [--reset | -r] [--force]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, send an nvme Format Namespace admin command and provides the results.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1). If the character device is given, and the controller does not support formatting of particular namespaces (ID_CTRL.FNA bit 0 enabled), then all namespaces will be formatted. If FNA is disabled, then the namespace identifier must be specified with the <i>namespace-id</i> option; specify a value of 0xffffffff to send the format to all namespaces. If the block device is given, the namespace identifier will default to the namespace ID of the block device given, but can be overridden with the same option.</p>
<p>Note, the numeric suffix on the character device, for example the <i>0</i> in /dev/nvme0, does NOT indicate this device handle is the parent controller of any namespaces with the same suffix. The namespace handle’s numeral may be coming from the subsystem identifier, which is independent of the controller’s identifier. Do not assume any particular device relationship based on their names. If you do, you may irrevocably erase data on an unintended device.</p>
<p>On success, the program will automatically issue BLKRRPART ioctl to force rescanning the namespaces. If the driver is recent enough, this will automatically update the physical block size. If it is not recent enough, you will need to remove and rescan your device some other way for the new block size to be visible, if the size was changed with this command.</p> <h2>OPTIONS</h2>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Send the format command for the specified nsid. This can be used to override the default value for either character device (unspecified) or the block device (result from NVME_IOCTL_ID).</p>
<p>-l &lt;lbaf&gt;, --lbaf=&lt;lbaf&gt;</p>
<p>LBA Format: This field specifies the LBA format to apply to the NVM media. This corresponds to the LBA formats indicated in the Identify Namespace command. Conflicts with --block-size argument. Defaults to 0.</p>
<p>-b &lt;block size&gt;, --block-size=&lt;block size&gt;</p>
<p>Block Size: This field is used to specify the target block size to format to. Potential lbaf values will be scanned and the lowest numbered will be selected for the format operation. Conflicts with --lbaf argument.</p>
<p>-s &lt;ses&gt;, --ses=&lt;ses&gt;</p>
<p>Secure Erase Settings: This field specifies whether a secure erase should be performed as part of the format and the type of the secure erase operation. The erase applies to all user data, regardless of location (e.g., within an exposed LBA, within a cache, within deallocated LBAs, etc). Defaults to 0.</p><table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Value</td> <td style="vertical-align: top;">Definition</td> </tr> <tr> <td style="vertical-align: top;">0</td> <td style="vertical-align: top;">No secure erase operation requested</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">User Data Erase: All user data shall be erased, contents of the user data after the erase is indeterminate (e.g., the user data may be zero filled, one filled, etc). The controller may perform a cryptographic erase when a User Data Erase is requested if all user data is encrypted.</td> </tr> <tr> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Cryptographic Erase: All user data shall be erased cryptographically. This is accomplished by deleting the encryption key.</td> </tr> <tr> <td style="vertical-align: top;">3–7</td> <td style="vertical-align: top;">Reserved</td> </tr>
</table>
 <p>-p &lt;pil&gt;, --pil=&lt;pil&gt;</p>
<p>Protection Information Location: If set to ‘1’ and protection information is enabled, then protection information is transferred as the first bytes of metadata. If cleared to ‘0’ and protection information is enabled, then protection information is transferred as the last bytes of metadata. Defaults to 0.</p>
<p>-i &lt;pi&gt;, --pi=&lt;pi&gt;</p>
<p>Protection Information: This field specifies whether end-to-end data protection is enabled and the type of protection information. Defaults to 0.</p><table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Value</td> <td style="vertical-align: top;">Definition</td> </tr> <tr> <td style="vertical-align: top;">0</td> <td style="vertical-align: top;">Protection information is not enabled</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">Protection information is enabled, Type 1</td> </tr> <tr> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Protection information is enabled, Type 2</td> </tr> <tr> <td style="vertical-align: top;">3</td> <td style="vertical-align: top;">Protection information is enabled, Type 3</td> </tr> <tr> <td style="vertical-align: top;">4–7</td> <td style="vertical-align: top;">Reserved</td> </tr>
</table>
 <p>-m &lt;ms&gt;, --ms=&lt;ms&gt;</p>
<p>Metadata Settings: This field is set to ‘1’ if the metadata is transferred as part of an extended data LBA. This field is cleared to ‘0’ if the metadata is transferred as part of a separate buffer. The metadata may include protection information, based on the Protection Information (PI) field. Defaults to 0.</p>
<p>-r, --reset</p>
<p>Issue a reset after successful format. Must use the character device for this.</p>
<p>--force</p>
<p>Just send the command immediately without warning of the implications.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value 600,000. In milliseconds.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Format the device using all defaults:</p> <pre># nvme format /dev/nvme0n1</pre> 
<p>•Format namespace 1 with user data secure erase settings and protection information:</p> <pre># nvme format /dev/nvme0 --namespace-id=1 --ses=1 --pi=1</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
