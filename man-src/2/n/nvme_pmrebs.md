---
title: "nvme_pmrebs(2)"
name: "nvme_pmrebs"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_pmrebs/"
description: "enum nvme_pmrebs – This field indicates the persistent memory region elasticity buffer size"
---

<p>enum nvme_pmrebs – This field indicates the persistent memory region elasticity buffer size</p> <h2>SYNOPSIS</h2>
<p>enum nvme_pmrebs { NVME_PMREBS_PMRSZU_SHIFT , NVME_PMREBS_RBB_SHIFT , NVME_PMREBS_PMRWBZ_SHIFT , NVME_PMREBS_PMRSZU_MASK , NVME_PMREBS_RBB_MASK , NVME_PMREBS_PMRWBZ_MASK , NVME_PMREBS_PMRSZU_B , NVME_PMREBS_PMRSZU_1K , NVME_PMREBS_PMRSZU_1M , NVME_PMREBS_PMRSZU_1G</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_PMREBS_PMRSZU_SHIFT</dt> 
<dd>Shift amount to get the PMR elasticity buffer size units</dd> 
<dt>NVME_PMREBS_RBB_SHIFT</dt> 
<dd>Shift amount to get the read bypass behavior</dd> 
<dt>NVME_PMREBS_PMRWBZ_SHIFT</dt> 
<dd>Shift amount to get the PMR elasticity buffer size base</dd> 
<dt>NVME_PMREBS_PMRSZU_MASK</dt> 
<dd>Mask to get the PMR elasticity buffer size units</dd> 
<dt>NVME_PMREBS_RBB_MASK</dt> 
<dd>Mask to get the read bypass behavior</dd> 
<dt>NVME_PMREBS_PMRWBZ_MASK</dt> 
<dd>Mask to get the PMR elasticity buffer size base</dd> 
<dt>NVME_PMREBS_PMRSZU_B</dt> 
<dd>Bytes</dd> 
<dt>NVME_PMREBS_PMRSZU_1K</dt> 
<dd>1 KiB</dd> 
<dt>NVME_PMREBS_PMRSZU_1M</dt> 
<dd>1 MiB</dd> 
<dt>NVME_PMREBS_PMRSZU_1G</dt> 
<dd>1 GiB</dd>
</dl>
