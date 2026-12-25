---
title: "nvme-ocp-set-dssd-power-state-feature(1)"
name: "nvme-ocp-set-dssd-power-state-feature"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-ocp-set-dssd-power-state-feature/"
description: "nvme-ocp-set-dssd-power-state-feature – Set DSSD Power State"
---

<p>nvme-ocp-set-dssd-power-state-feature – Set DSSD Power State</p> <h2>SYNOPSIS</h2>
<pre><code>nvme ocp set-dssd-power-state-feature &lt;device&gt;
                        [--power-state=&lt;fmt&gt; | -p &lt;fmt&gt;] [--no-uuid | -n]
                        [--save | -s]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, retrieves OCP DSSD Power state Feature</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or block device (ex: /dev/nvme0n1).</p>
<p>This will only work on OCP compliant devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-p &lt;fmt&gt;, --power-state=&lt;fmt&gt;</p>
<p>DSSD Power State to set in watts.</p> <h2>EXAMPLES</h2>
<p>•Has the program issue a set-dssd-power-state-feature command to set DSSD Power State to set in watts.</p> <pre># nvme ocp set-dssd-power-state-feature /dev/nvme0 -p &lt;value&gt; -s &lt;value&gt; -n &lt;value&gt;</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
