---

title: "nvme-subsystem-reset(1)"
name: "nvme-subsystem-reset"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-subsystem-reset/"
description: "nvme-subsystem-reset – Reset the nvme subsystem."
---

<p>nvme-subsystem-reset – Reset the nvme subsystem.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme subsystem-reset &lt;device&gt;
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Requests NVMe subsystem reset. The &lt;device&gt; param is mandatory and must be an NVMe character device (ex: /dev/nvme0).</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Resets the subsystem.</p> <pre># nvme subsystem-reset /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
