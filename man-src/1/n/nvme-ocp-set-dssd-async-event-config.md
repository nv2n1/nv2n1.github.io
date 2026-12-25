---
title: "nvme-ocp-set-dssd-async-event-config(1)"
name: "nvme-ocp-set-dssd-async-event-config"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-ocp-set-dssd-async-event-config/"
description: "nvme-ocp-set-dssd-async-event-config – Set DSSD asynchronous event configuration"
---

<p>nvme-ocp-set-dssd-async-event-config – Set DSSD asynchronous event configuration</p> <h2>SYNOPSIS</h2>
<pre><code>nvme ocp set-dssd-async-event-config &lt;device&gt; [--enable-panic-notices | -e] [--save | -s]</code></pre><h2>DESCRIPTION</h2>
<p>Set DSSD asynchronous event configuration</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or block device (ex: /dev/nvme0n1).</p>
<p>This will only work on OCP compliant devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-e, --enable-panic-notices</p>
<p>Set enable panic notices [0]</p>
<p>-s, --save</p>
<p>Save the attribute so that it persists through all power states and resets.</p> <h2>EXAMPLES</h2>
<p>•Has the program issue a set-dssd-async-event-config to enable panic notices, persisting through power states.</p> <pre># nvme ocp set-dssd-async-event-config /dev/nvme0 -e -s</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
