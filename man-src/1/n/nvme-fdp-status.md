---
title: "nvme-fdp-status(1)"
name: "nvme-fdp-status"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-fdp-status/"
description: "nvme-fdp-status – Get Reclaim Unit Handle Status"
---

<p>nvme-fdp-status – Get Reclaim Unit Handle Status</p> <h2>SYNOPSIS</h2>
<pre><code>nvme fdp status &lt;device&gt; [--namespace-id=&lt;NUM&gt; | -n &lt;NUM&gt;] [--raw-binary | -b]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, provide information about Reclaim Unit Handles that are accessible by the specified namespace.</p> <h2>OPTIONS</h2>
<p>-n &lt;NUM&gt;, --namespace-id=&lt;NUM&gt;</p>
<p>Namespace identifier.</p>
<p>-b, --raw-binary</p>
<p>Print the raw buffer to the standard output stream.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i>, or <i>binary</i>. Only one output format can be used at a time.</p> <h2>NVME</h2>
<p>Part of nvme-cli</p>
