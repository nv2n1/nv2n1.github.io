---
title: "nvme_init_copy_range_f3(2)"
name: "nvme_init_copy_range_f3"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_init_copy_range_f3/"
description: "nvme_init_copy_range_f3 – Constructs a copy range f3 structure"
---

<p>nvme_init_copy_range_f3 – Constructs a copy range f3 structure</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_init_copy_range_f3 (struct nvme_copy_range_f3 *copy , __u32 *snsids , __u16 *nlbs , __u64 *slbas , __u16 *sopts , __u64 *eilbrts , __u32 *elbatms , __u32 *elbats , __u16 nr );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>copy</dt> 
<dd>Copy range array</dd> 
<dt>snsids</dt> 
<dd>Source namespace identifier</dd> 
<dt>nlbs</dt> 
<dd>Number of logical blocks</dd> 
<dt>slbas</dt> 
<dd>Starting LBA</dd> 
<dt>sopts</dt> 
<dd>Source options</dd> 
<dt>eilbrts</dt> 
<dd>Expected initial logical block reference tag</dd> 
<dt>elbatms</dt> 
<dd>Expected logical block application tag mask</dd> 
<dt>elbats</dt> 
<dd>Expected logical block application tag</dd> 
<dt>nr</dt> 
<dd>Number of descriptors to construct</dd>
</dl>
