---
title: "nvme-ocp-get-dssd-async-event-config(1)"
name: "nvme-ocp-get-dssd-async-event-config"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-ocp-get-dssd-async-event-config/"
description: "nvme-ocp-get-dssd-async-event-config – Get dssd-async-event-config value"
---

<p>nvme-ocp-get-dssd-async-event-config – Get dssd-async-event-config value</p> <h2>SYNOPSIS</h2>
<pre><code>nvme ocp get-dssd-async-event-config &lt;device&gt; [--sel=&lt;select&gt; | -s &lt;select&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Get dssd-async-event-config.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or block device (ex: /dev/nvme0n1).</p>
<p>This will only work on OCP compliant devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-s &lt;select&gt;, --sel=&lt;select&gt;</p>
<p>Select (SEL): This field specifies which value of the attributes to return in the provided data:</p><table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Select</td> <td style="vertical-align: top;">Description</td> </tr> <tr> <td style="vertical-align: top;">0</td> <td style="vertical-align: top;">Current</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">Default</td> </tr> <tr> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Saved</td> </tr> <tr> <td style="vertical-align: top;">3</td> <td style="vertical-align: top;">Supported capabilities</td> </tr> <tr> <td style="vertical-align: top;">4-7</td> <td style="vertical-align: top;">Reserved</td> </tr>
</table>
 <h2>EXAMPLES</h2>
<p>•Has the program issue a get-dssd-async-event-config to retrieve the saved 0xC9 get features.</p> <pre># nvme ocp get-dssd-async-event-config /dev/nvme0 -s 2</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
