---
title: "nvme_init_dsm_range(2)"
name: "nvme_init_dsm_range"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_init_dsm_range/"
description: "nvme_init_dsm_range – Constructs a data set range structure"
---

<p>nvme_init_dsm_range – Constructs a data set range structure</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_init_dsm_range (struct nvme_dsm_range *dsm , __u32 *ctx_attrs , __u32 *llbas , __u64 *slbas , __u16 nr_ranges );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>dsm</dt> 
<dd>DSM range array</dd> 
<dt>ctx_attrs</dt> 
<dd>Array of context attributes</dd> 
<dt>llbas</dt> 
<dd>Array of length in logical blocks</dd> 
<dt>slbas</dt> 
<dd>Array of starting logical blocks</dd> 
<dt>nr_ranges</dt> 
<dd>The size of the dsm arrays</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Each array must be the same size of size 'nr_ranges'. This is intended to be used with constructing a payload for <b>nvme_dsm</b>.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received or -errno otherwise.</p>
