---
title: "nvme_pmr_throughput(2)"
name: "nvme_pmr_throughput"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_pmr_throughput/"
description: "nvme_pmr_throughput – Calculate throughput of persistent memory buffer"
---

<p>nvme_pmr_throughput – Calculate throughput of persistent memory buffer</p> <h2>SYNOPSIS</h2>
<pre><code>__u64 nvme_pmr_throughput (__u32 pmrswtp );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pmrswtp</dt> 
<dd>Value from controller register NVME_REG_PMRSWTP</dd>
</dl> <h2>RETURN</h2>
<p>throughput of controller persistent memory buffer in bytes/second</p>
