---
title: "nvme-ocp-get-plp-health-check-interval(1)"
name: "nvme-ocp-get-plp-health-check-interval"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-ocp-get-plp-health-check-interval/"
description: "nvme-ocp-get-plp-health-check-interval – Define and print plp-health-check-interval value"
---

<p>nvme-ocp-get-plp-health-check-interval – Define and print plp-health-check-interval value</p> <h2>SYNOPSIS</h2>
<pre><code>nvme ocp get-plp-health-check-interval &lt;device&gt; [--sel=&lt;select&gt; | -s &lt;select&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Define plp-health-check-interval. No argument prints current mode.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or block device (ex: /dev/nvme0n1).</p>
<p>This will only work on OCP compliant devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-s &lt;select&gt;, --sel=&lt;select&gt;</p>
<p>Select (SEL): This field specifies which value of the attributes to return in the provided data:</p><table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Select</td> <td style="vertical-align: top;">Description</td> </tr> <tr> <td style="vertical-align: top;">0</td> <td style="vertical-align: top;">Current</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">Default</td> </tr> <tr> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Saved</td> </tr> <tr> <td style="vertical-align: top;">3</td> <td style="vertical-align: top;">Supported capabilities</td> </tr> <tr> <td style="vertical-align: top;">4-7</td> <td style="vertical-align: top;">Reserved</td> </tr>
</table>
 <h2>EXAMPLES</h2>
<p>•Has the program issue a get-plp-health-check-interval to retrieve the 0xC6 get features.</p> <pre># nvme ocp get-plp-health-check-interval /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
