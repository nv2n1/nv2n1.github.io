---
title: "nvme-ocp-get-dssd-power-state-feature(1)"
name: "nvme-ocp-get-dssd-power-state-feature"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-ocp-get-dssd-power-state-feature/"
description: "nvme-ocp-get-dssd-power-state-feature – Get DSSD Power State"
---

<p>nvme-ocp-get-dssd-power-state-feature – Get DSSD Power State</p> <h2>SYNOPSIS</h2>
<pre><code>nvme ocp get-dssd-power-state-feature &lt;device&gt;
                        [--sel=&lt;select&gt; | -S &lt;select&gt;] [--all | -a]
                        [--no-uuid | -n]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, retrieves OCP DSSD Power State. Passing --all calls NVMe Get Feature three times, returning all three of the Current, Default, and Saved values.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or block device (ex: /dev/nvme0n1).</p>
<p>This will only work on OCP compliant devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-S &lt;select&gt;, --sel=&lt;select&gt;</p>
<p>Select (SEL): This field specifies which value of the attributes to return in the provided data:</p><table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Select</td> <td style="vertical-align: top;">Description</td> </tr> <tr> <td style="vertical-align: top;">0</td> <td style="vertical-align: top;">Current</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">Default</td> </tr> <tr> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Saved</td> </tr> <tr> <td style="vertical-align: top;">3</td> <td style="vertical-align: top;">Supported capabilities</td> </tr> <tr> <td style="vertical-align: top;">4-7</td> <td style="vertical-align: top;">Reserved</td> </tr>
</table>
 <p>-a, --all</p>
<p>Print out all 3 values at once - Current DSSD Power State, Default DSSD Power State, and Saved DSSD Power State</p>
<p>-n, --no-uuid</p>
<p>Do not try to automatically detect UUID index for this command (required for old OCP 1.0 support)</p> <h2>EXAMPLES</h2>
<p>•Has the program issue a get-dssd-power-state-feature command to get the Curent DSSD Power State in watts.</p> <pre># nvme ocp get-dssd-power-state-feature /dev/nvme0 -S 0</pre> 
<p>•Has the program issue a get-dssd-power-state-feature command to get all three DSSD Power States in watts.</p> <pre># nvme ocp get-dssd-power-state-feature /dev/nvme0 -a</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
