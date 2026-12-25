---
title: "nvme-ocp-telemetry-string-log(1)"
name: "nvme-ocp-telemetry-string-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-ocp-telemetry-string-log/"
description: "nvme-ocp-telemetry-string-log – Retrieve OCP Telemetry String Log page"
---

<p>nvme-ocp-telemetry-string-log – Retrieve OCP Telemetry String Log page</p> <h2>SYNOPSIS</h2>
<pre><code>nvme ocp telemetry-string-log &lt;device&gt;
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;]
                        [--output-file=&lt;file&gt; | -f &lt;file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, Retrieve OCP Telemetry String Log page</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0) or block device (ex: /dev/nvme0n1).</p>
<p>This will only work on OCP compliant devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>This option will set the reporting format to normal, json, or binary. Only one output format can be used at a time.</p>
<p>-f &lt;file&gt;, --output-file=&lt;file&gt;</p>
<p>Filepath name to where binary output data will be saved to.</p> <h2>EXAMPLES</h2>
<p>•Has the program issue a telemetry-string-log command to get the log page data from bin file.</p> <pre># nvme ocp telemetry-string-log /dev/nvme0n1</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
