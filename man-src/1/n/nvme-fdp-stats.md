---
title: "nvme-fdp-stats(1)"
name: "nvme-fdp-stats"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-fdp-stats/"
description: "nvme-fdp-stats – Get Flexible Data Placement Statistics"
---

<p>nvme-fdp-stats – Get Flexible Data Placement Statistics</p> <h2>SYNOPSIS</h2>
<pre><code>nvme fdp stats &lt;device&gt; [--endgrp-id=&lt;NUM&gt; | -e &lt;NUM&gt;] [--raw-binary | -b]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, provide information about the FDP configuration over the life of the FDP configuration in an Endurance Group.</p> <h2>OPTIONS</h2>
<p>-e &lt;NUM&gt;, --endgrp-id=&lt;NUM&gt;</p>
<p>The endurance group identifier to use when requesting the log page.</p>
<p>-b, --raw-binary</p>
<p>Print the raw buffer to the standard output stream.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i>, or <i>binary</i>. Only one output format can be used at a time.</p> <h2>NVME</h2>
<p>Part of nvme-cli</p>
