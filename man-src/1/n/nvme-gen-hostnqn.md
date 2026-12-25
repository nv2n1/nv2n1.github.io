---
title: "nvme-gen-hostnqn(1)"
name: "nvme-gen-hostnqn"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-gen-hostnqn/"
description: "nvme-gen-hostnqn – Generate a host NVMe Qualified Name"
---

<p>nvme-gen-hostnqn – Generate a host NVMe Qualified Name</p> <h2>SYNOPSIS</h2>
<pre><code>nvme gen-hostnqn [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Generate a random host NQN in the form: nqn.2014-08.org.nvmexpress:uuid:1b4e28ba-2fa1-11d2-883f-0016d3cca427 and prints it to stdout.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>nvme gen-hostnqn</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
