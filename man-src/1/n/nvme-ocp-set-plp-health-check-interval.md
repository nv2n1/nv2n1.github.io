---
title: "nvme-ocp-set-plp-health-check-interval(1)"
name: "nvme-ocp-set-plp-health-check-interval"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-ocp-set-plp-health-check-interval/"
description: "nvme-ocp-set-plp-health-check-interval – Define and set PLP health check interval"
---

<p>nvme-ocp-set-plp-health-check-interval – Define and set PLP health check interval</p> <h2>SYNOPSIS</h2>
<pre><code>nvme ocp set-plp-health-check-interval &lt;device&gt; [--plp_health_interval=&lt;plp_health_interval&gt; | -p &lt;plp_health_interval&gt;] [--save | -s] [--no-uuid | -n]</code></pre><h2>DESCRIPTION</h2>
<p>Define Set PLP health check interval. No argument prints current mode.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or block device (ex: /dev/nvme0n1).</p>
<p>This will only work on OCP compliant devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-p &lt;plp_health_interval&gt;, --plp_health_interval=&lt;plp_health_interval&gt;</p>
<p>Set the plp health check interval [31:16]</p>
<p>-n, --no-uuid</p>
<p>Do not try to automatically detect UUID index for this command (required for old OCP 1.0 support)</p>
<p>-s, --save</p>
<p>Save the attribute so that it persists through all power states and resets.</p> <h2>EXAMPLES</h2>
<p>•Has the program issue a set-plp-health-check-interval to retrieve the 0xC6 set features.</p> <pre># nvme ocp eol-plp-failure-mode /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
