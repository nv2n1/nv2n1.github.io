---
title: "nvme-ocp-eol-plp-failure-mode(1)"
name: "nvme-ocp-eol-plp-failure-mode"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-ocp-eol-plp-failure-mode/"
description: "nvme-ocp-eol-plp-failure-mode – Define and print EOL or PLP circuitry failure mode"
---

<p>nvme-ocp-eol-plp-failure-mode – Define and print EOL or PLP circuitry failure mode</p> <h2>SYNOPSIS</h2>
<pre><code>nvme ocp eol-plp-failure-mode &lt;device&gt; [--mode=&lt;mode&gt; | -m &lt;mode&gt;]
                        [--no-uuid | -n] [--save | -s]
                        [--sel=&lt;select&gt; | -S &lt;select&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Define EOL or PLP circuitry failure mode. No argument prints current mode.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or block device (ex: /dev/nvme0n1).</p>
<p>This will only work on OCP compliant devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-m &lt;mode&gt;, --mode=&lt;mode&gt;</p>
<p>Set the EOL or PLP circuitry failure mode to [0-3] (<i>0: default</i>, <i>1: rom</i>, <i>2: wtm</i> or <i>3: normal</i>). Only one mode can be used at a time. The default is rom.</p>
<p>-n, --no-uuid</p>
<p>Do not try to automatically detect UUID index for this command (required for old OCP 1.0 support)</p>
<p>-s, --save</p>
<p>Save the attribute so that it persists through all power states and resets.</p>
<p>-s &lt;select&gt;, --sel=&lt;select&gt;</p>
<p>Select (SEL): This field specifies which value of the attributes to return in the provided data:</p><table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Select</td> <td style="vertical-align: top;">Description</td> </tr> <tr> <td style="vertical-align: top;">0</td> <td style="vertical-align: top;">Current</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">Default</td> </tr> <tr> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Saved</td> </tr> <tr> <td style="vertical-align: top;">3</td> <td style="vertical-align: top;">Supported capabilities</td> </tr> <tr> <td style="vertical-align: top;">4-7</td> <td style="vertical-align: top;">Reserved</td> </tr>
</table>
 <h2>EXAMPLES</h2>
<p>•Has the program issue a eol-plp-failure-mode to retrieve the 0xC2 get features.</p> <pre># nvme ocp eol-plp-failure-mode /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
