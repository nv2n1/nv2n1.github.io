---
title: "nvme-sanitize(1)"
name: "nvme-sanitize"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sanitize/"
description: "nvme-sanitize – Send NVMe Sanitize Command, return result"
---

<p>nvme-sanitize – Send NVMe Sanitize Command, return result</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sanitize &lt;device&gt; [--no-dealloc | -d] [--oipbp | -i]
                        [--owpass=&lt;overwrite-pass-count&gt; | -n &lt;overwrite-pass-count&gt;]
                        [--ause | -u] [--sanact=&lt;action&gt; | -a &lt;action&gt;]
                        [--ovrpat=&lt;overwrite-pattern&gt; | -p &lt;overwrite-pattern&gt;]
                        [--emvs | -e] [--force]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends a Sanitize command and provides the result.</p>
<p>The &lt;device&gt; parameter is mandatory NVMe character device (ex: /dev/nvme0).</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-d, --no-dealloc</p>
<p>No Deallocate After Sanitize: If set, then the controller shall not deallocate any logical blocks as a result of successfully completing the sanitize operation. If cleared, then the controller should deallocate logical blocks as a result of successfully completing the sanitize operation. This bit shall be ignored if the Sanitize Action field is set to 001b (i.e., Exit Failure Mode).</p>
<p>-i, --oipbp</p>
<p>Overwrite Invert Pattern Between Passes: If set, then the Overwrite Pattern shall be inverted between passes. If cleared, then the overwrite pattern shall not be inverted between passes. This bit shall be ignored unless the Sanitize Action field is set to 011b (i.e., Overwrite).</p>
<p>-n &lt;overwrite-pass-count&gt;, --owpass=&lt;overwrite-pass-count&gt;</p>
<p>Overwrite Pass Count: This field specifies the number of overwrite passes (i.e., how many times the media is to be overwritten) using the data from the Overwrite Pattern field of this command. A value of 0 specifies 16 overwrite passes. This field shall be ignored unless the Sanitize Action field is set to 011b (i.e., Overwrite).</p>
<p>-u, --ause</p>
<p>Allow Unrestricted Sanitize Exit: If set, then the sanitize operation is performed in unrestricted completion mode. If cleared then the sanitize operation is performed in restricted completion mode. This bit shall be ignored if the Sanitize Action field is set to 001b (i.e., Exit Failure Mode).</p>
<p>-a &lt;action&gt;, --sanact=&lt;action&gt;</p>
<p>Sanitize Action:</p><table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Value</td> <td style="vertical-align: top;">Definition</td> </tr> <tr> <td style="vertical-align: top;">0x00</td> <td style="vertical-align: top;">Reserved</td> </tr> <tr> <td style="vertical-align: top;">0x01 | <i>exit-failure</i></td> <td style="vertical-align: top;">Exit Failure Mode</td> </tr> <tr> <td style="vertical-align: top;">0x02 | <i>start-block-erase</i></td> <td style="vertical-align: top;">Start a Block Erase sanitize operation</td> </tr> <tr> <td style="vertical-align: top;">0x03 | <i>start-overwrite</i></td> <td style="vertical-align: top;">Start an Overwrite sanitize operation</td> </tr> <tr> <td style="vertical-align: top;">0x04 | <i>start-crypto-erase</i></td> <td style="vertical-align: top;">Start a Crypto Erase sanitize operation</td> </tr> <tr> <td style="vertical-align: top;">0x05 | <i>exit-media-verification</i></td> <td style="vertical-align: top;">Exit Media Verification State</td> </tr>
</table>
 <p>-p &lt;overwrite-pattern&gt;, --ovrpat=&lt;overwrite-pattern&gt;</p>
<p>Overwrite Pattern: This field is ignored unless the Sanitize Action field in Command Dword 10 is set to 011b (i.e., Overwrite). This field specifies a 32-bit pattern that is used for the Overwrite sanitize operation.</p>
<p>-e, --emvs</p>
<p>Enter Media Verification State: If set, then the Media Verification state shall be entered if sanitize processing completes successfully. If cleared, then this bit shall have no effect. If SANACT field does not specify starting a sanitize operation (i.e., is set to any value other than 010b, 011b, or 100b), then this bit shall be ignored by the controller.</p>
<p>--force</p>
<p>Ignore namespace is currently busy and performed the operation even though.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Has the program issue Sanitize Command :</p> <pre># nvme sanitize /dev/nvme0 -a 0x02
# nvme sanitize /dev/nvme0 --sanact=0x01
# nvme sanitize /dev/nvme0 --sanact=start-overwrite</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
