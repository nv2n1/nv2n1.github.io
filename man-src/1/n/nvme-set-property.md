---
title: "nvme-set-property(1)"
name: "nvme-set-property"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-set-property/"
description: "nvme-set-property – Writes and shows the defined NVMe controller property for NVMe over Fabric"
---

<p>nvme-set-property – Writes and shows the defined NVMe controller property for NVMe over Fabric</p> <h2>SYNOPSIS</h2>
<pre><code>nvme set-property &lt;device&gt; [--offset=&lt;offset&gt; | -O &lt;offset&gt;]
                        [--value=&lt;val&gt; | -V &lt;val&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Writes and shows the defined NVMe controller property for NVMe over Fabric.</p> <h2>OPTIONS</h2>
<p>-O &lt;offset&gt;, --offset=&lt;offset&gt;</p>
<p>The offset of the property.</p>
<p>-V &lt;val&gt;, --value=&lt;val&gt;</p>
<p>The value of the property to be set.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>No examples (yet).</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
