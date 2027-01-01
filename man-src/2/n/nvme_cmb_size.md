---
title: "nvme_cmb_size(2)"
name: "nvme_cmb_size"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_cmb_size/"
description: "nvme_cmb_size – Calculate size of the controller memory buffer"
---

<p>nvme_cmb_size – Calculate size of the controller memory buffer</p> <h2>SYNOPSIS</h2>
<pre><code>__u64 nvme_cmb_size (__u32 cmbsz );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>cmbsz</dt> 
<dd>Value from controller register NVME_REG_CMBSZ</dd>
</dl> <h2>RETURN</h2>
<p>size of controller memory buffer in bytes</p>
