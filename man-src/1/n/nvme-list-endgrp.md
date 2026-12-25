---
title: "nvme-list-endgrp(1)"
name: "nvme-list-endgrp"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-list-endgrp/"
description: "nvme-list-endgrp – Send NVMe Identify Endurance Group List, return result and structure"
---

<p>nvme-list-endgrp – Send NVMe Identify Endurance Group List, return result and structure</p> <h2>SYNOPSIS</h2>
<pre><code>nvme list-endgrp &lt;device&gt; [--endgrp-id=&lt;endgrp-id&gt; | -i &lt;endgrp-id&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends an identify command for endurance group list and provides the result and returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1). An Endurance Group List of up to 2,047 Endurance Group Identifiers in increasing order is returned containing an Endurance Group Identifier greater than or equal to the value specified in the CDW11.ENDGID field.</p> <h2>OPTIONS</h2>
<p>-i &lt;endgrp-id&gt;, --endgrp-id=&lt;endgrp-id&gt;</p>
<p>Retrieve the identify endurance group list structure starting for the given endurance group id.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>No examples yet.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
