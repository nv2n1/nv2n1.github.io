---
title: "nvme_lbaf_rp(2)"
name: "nvme_lbaf_rp"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lbaf_rp/"
description: "enum nvme_lbaf_rp – This field indicates the relative performance of the LBA format indicated relative to other LBA formats supported by the controller."
---

<p>enum nvme_lbaf_rp – This field indicates the relative performance of the LBA format indicated relative to other LBA formats supported by the controller.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_lbaf_rp { NVME_LBAF_RP_BEST , NVME_LBAF_RP_BETTER , NVME_LBAF_RP_GOOD , NVME_LBAF_RP_DEGRADED , NVME_LBAF_RP_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_LBAF_RP_BEST</dt> 
<dd>Best performance</dd> 
<dt>NVME_LBAF_RP_BETTER</dt> 
<dd>Better performance</dd> 
<dt>NVME_LBAF_RP_GOOD</dt> 
<dd>Good performance</dd> 
<dt>NVME_LBAF_RP_DEGRADED</dt> 
<dd>Degraded performance</dd> 
<dt>NVME_LBAF_RP_MASK</dt> 
<dd>Mask to get the relative performance value from the field</dd>
</dl>
