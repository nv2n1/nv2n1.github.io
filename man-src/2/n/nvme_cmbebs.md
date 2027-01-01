---
title: "nvme_cmbebs(2)"
name: "nvme_cmbebs"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_cmbebs/"
description: "enum nvme_cmbebs – This field indicates the controller memory buffer elasticity buffer size"
---

<p>enum nvme_cmbebs – This field indicates the controller memory buffer elasticity buffer size</p> <h2>SYNOPSIS</h2>
<p>enum nvme_cmbebs { NVME_CMBEBS_CMBSZU_SHIFT , NVME_CMBEBS_RBB_SHIFT , NVME_CMBEBS_CMBWBZ_SHIFT , NVME_CMBEBS_CMBSZU_MASK , NVME_CMBEBS_RBB_MASK , NVME_CMBEBS_CMBWBZ_MASK , NVME_CMBEBS_CMBSZU_B , NVME_CMBEBS_CMBSZU_1K , NVME_CMBEBS_CMBSZU_1M , NVME_CMBEBS_CMBSZU_1G</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CMBEBS_CMBSZU_SHIFT</dt> 
<dd>Shift amount to get the CMB elasticity buffer size units</dd> 
<dt>NVME_CMBEBS_RBB_SHIFT</dt> 
<dd>Shift amount to get the read bypass behavior</dd> 
<dt>NVME_CMBEBS_CMBWBZ_SHIFT</dt> 
<dd>Shift amount to get the CMB elasiticity buffer size base</dd> 
<dt>NVME_CMBEBS_CMBSZU_MASK</dt> 
<dd>Mask to get the CMB elasticity buffer size units</dd> 
<dt>NVME_CMBEBS_RBB_MASK</dt> 
<dd>Mask to get the read bypass behavior</dd> 
<dt>NVME_CMBEBS_CMBWBZ_MASK</dt> 
<dd>Mask to get the CMB elasiticity buffer size base</dd> 
<dt>NVME_CMBEBS_CMBSZU_B</dt> 
<dd>Bytes granularity</dd> 
<dt>NVME_CMBEBS_CMBSZU_1K</dt> 
<dd>1 KiB granularity</dd> 
<dt>NVME_CMBEBS_CMBSZU_1M</dt> 
<dd>1 MiB granularity</dd> 
<dt>NVME_CMBEBS_CMBSZU_1G</dt> 
<dd>1 GiB granularity</dd>
</dl>
