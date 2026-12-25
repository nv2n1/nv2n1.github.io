---
title: "nvme-id-domain(1)"
name: "nvme-id-domain"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-id-domain/"
description: "nvme-id-domain – Send NVMe Identify Domain List, return result and structure"
---

<p>nvme-id-domain – Send NVMe Identify Domain List, return result and structure</p> <h2>SYNOPSIS</h2>
<pre><code>nvme id-domain &lt;device&gt; [--dom-id=&lt;domain_id&gt; | -d &lt;domain_id&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, send an identify command and return the domain list data structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p> <h2>OPTIONS</h2>
<p>-d &lt;domain_id&gt;, --dom-id=&lt;domain_id&gt;</p>
<p>Retrieve the identify domain list data structure for the given domain id. If this value is not given, domain id will be 0xffff.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>No examples yet.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
