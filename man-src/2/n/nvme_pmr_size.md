---
title: "nvme_pmr_size(2)"
name: "nvme_pmr_size"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_pmr_size/"
description: "nvme_pmr_size – Calculate size of persistent memory region elasticity buffer"
---

<p>nvme_pmr_size – Calculate size of persistent memory region elasticity buffer</p> <h2>SYNOPSIS</h2>
<pre><code>__u64 nvme_pmr_size (__u32 pmrebs );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pmrebs</dt> 
<dd>Value from controller register NVME_REG_PMREBS</dd>
</dl> <h2>RETURN</h2>
<p>size of controller persistent memory buffer in bytes</p>
