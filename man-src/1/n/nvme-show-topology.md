---
title: "nvme-show-topology(1)"
name: "nvme-show-topology"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-show-topology/"
description: "nvme-show-topology – Show topology of all NVMe subsystems"
---

<p>nvme-show-topology – Show topology of all NVMe subsystems</p> <h2>SYNOPSIS</h2>
<pre><code>nvme show-topology [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Show the topology of all NVMe subsystems.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i> or <i>json</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information in the output, showing nvme subsystems, controllers and namespaces separately and how they’re related to each other.</p>
<p>-r &lt;order&gt;, --ranking=&lt;order&gt;</p>
<p>Set the ranking orer to <i>namespace</i> (default) or <i>ctrl</i>. This option has only an effect for output format <i>normal</i>. The JSON output is always <i>namespace</i> ordered.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>nvme show-topology</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
