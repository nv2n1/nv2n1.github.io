---
title: "nvme-ocp-set-telemetry-profile(1)"
name: "nvme-ocp-set-telemetry-profile"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-ocp-set-telemetry-profile/"
description: "nvme-ocp-set-telemetry-profile – Set Telemetry Profile"
---

<p>nvme-ocp-set-telemetry-profile – Set Telemetry Profile</p> <h2>SYNOPSIS</h2>
<pre><code>nvme ocp set-telemetry-profile &lt;device&gt;
                        [--telemetry-profile-select=&lt;tps&gt; | -t &lt;tps&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sets the OCP Set Telemetry Profile Feature</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or block device (ex: /dev/nvme0n1).</p>
<p>This will only work on OCP compliant devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-t &lt;tps&gt;, --tps=&lt;tps&gt;</p>
<p>Telemetry Profile Select. The device shall collect debug data per the specified profile number.</p> <h2>EXAMPLES</h2>
<p>•Has the program issue a set-telemetry-profile command to use profile five.</p> <pre># nvme ocp set-telemetry-profile /dev/nvme0 -t 5</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
