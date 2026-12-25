---
title: "nvme-fdp-update(1)"
name: "nvme-fdp-update"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-fdp-update/"
description: "nvme-fdp-update – Reclaim Unit Handle Update"
---

<p>nvme-fdp-update – Reclaim Unit Handle Update</p> <h2>SYNOPSIS</h2>
<pre><code>nvme fdp update &lt;device&gt; [--namespace-id=&lt;NUM&gt; | -n &lt;NUM&gt;]
                        [--pids=&lt;NUM,&gt; | -p &lt;NUM,&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, update the given Placement Identifiers to reference a different Reclaim Unit accessible by the specified namespace.</p> <h2>OPTIONS</h2>
<p>-n &lt;NUM&gt;, --namespace-id=&lt;NUM&gt;</p>
<p>Namespace identifier.</p>
<p>-p &lt;NUM,&gt;, --pids=&lt;NUM,&gt;</p>
<p>Comma-separated list of placement identifiers to update.</p> <h2>NVME</h2>
<p>Part of nvme-cli</p>
