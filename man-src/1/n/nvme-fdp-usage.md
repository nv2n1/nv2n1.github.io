---
title: "nvme-fdp-usage(1)"
name: "nvme-fdp-usage"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-fdp-usage/"
description: "nvme-fdp-usage – Get Reclaim Unit Handle Usage"
---

<p>nvme-fdp-usage – Get Reclaim Unit Handle Usage</p> <h2>SYNOPSIS</h2>
<pre><code>nvme fdp usage &lt;device&gt; [--endgrp-id=&lt;NUM&gt; | -e &lt;NUM&gt;] [--raw-binary | -b]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, provide information about the Reclaim Unit Handles associated with the Placement Handles of the namespaces in the specified Endurance Group.</p> <h2>OPTIONS</h2>
<p>-e &lt;NUM&gt;, --endgrp-id=&lt;NUM&gt;</p>
<p>The endurance group identifier to use when requesting the log page.</p>
<p>-b, --raw-binary</p>
<p>Print the raw buffer to the standard output stream.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i>, or <i>binary</i>. Only one output format can be used at a time.</p> <h2>NVME</h2>
<p>Part of nvme-cli</p>
