---
title: "nvme-fdp-configs(1)"
name: "nvme-fdp-configs"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-fdp-configs/"
description: "nvme-fdp-configs – Get Flexible Data Placement Configurations"
---

<p>nvme-fdp-configs – Get Flexible Data Placement Configurations</p> <h2>SYNOPSIS</h2>
<pre><code>nvme fdp configs &lt;device&gt; [--endgrp-id=&lt;NUM&gt; | -e &lt;NUM&gt;]
                        [--human-readable | -H] [--raw-binary | -b]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, and the endurance group identifier specified, list the possible configurations for Flexible Data Placement.</p> <h2>OPTIONS</h2>
<p>-e &lt;NUM&gt;, --endgrp-id=&lt;NUM&gt;</p>
<p>The endurance group identifier to use when requesting the log page.</p>
<p>-H, --human-readable</p>
<p>Parse, print and describe individual parts of bitfields.</p>
<p>-b, --raw-binary</p>
<p>Print the raw buffer to the standard output stream.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i>, or <i>binary</i>. Only one output format can be used at a time.</p> <h2>NVME</h2>
<p>Part of nvme-cli</p>
