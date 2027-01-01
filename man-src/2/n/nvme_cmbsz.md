---
title: "nvme_cmbsz(2)"
name: "nvme_cmbsz"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_cmbsz/"
description: "enum nvme_cmbsz – This field indicates the controller memory buffer size"
---

<p>enum nvme_cmbsz – This field indicates the controller memory buffer size</p> <h2>SYNOPSIS</h2>
<p>enum nvme_cmbsz { NVME_CMBSZ_SQS_SHIFT , NVME_CMBSZ_CQS_SHIFT , NVME_CMBSZ_LISTS_SHIFT , NVME_CMBSZ_RDS_SHIFT , NVME_CMBSZ_WDS_SHIFT , NVME_CMBSZ_SZU_SHIFT , NVME_CMBSZ_SZ_SHIFT , NVME_CMBSZ_SQS_MASK , NVME_CMBSZ_CQS_MASK , NVME_CMBSZ_LISTS_MASK , NVME_CMBSZ_RDS_MASK , NVME_CMBSZ_WDS_MASK , NVME_CMBSZ_SZU_MASK , NVME_CMBSZ_SZ_MASK , NVME_CMBSZ_SZU_4K , NVME_CMBSZ_SZU_64K , NVME_CMBSZ_SZU_1M , NVME_CMBSZ_SZU_16M , NVME_CMBSZ_SZU_256M , NVME_CMBSZ_SZU_4G , NVME_CMBSZ_SZU_64G</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CMBSZ_SQS_SHIFT</dt> 
<dd>Shift amount to get the submission queue support</dd> 
<dt>NVME_CMBSZ_CQS_SHIFT</dt> 
<dd>Shift amount to get the completion queue support</dd> 
<dt>NVME_CMBSZ_LISTS_SHIFT</dt> 
<dd>Shift amount to get the PLP SGL list support</dd> 
<dt>NVME_CMBSZ_RDS_SHIFT</dt> 
<dd>Shift amount to get the read data support</dd> 
<dt>NVME_CMBSZ_WDS_SHIFT</dt> 
<dd>Shift amount to get the write data support</dd> 
<dt>NVME_CMBSZ_SZU_SHIFT</dt> 
<dd>Shift amount to get the size units</dd> 
<dt>NVME_CMBSZ_SZ_SHIFT</dt> 
<dd>Shift amount to get the size</dd> 
<dt>NVME_CMBSZ_SQS_MASK</dt> 
<dd>Mask to get the submission queue support</dd> 
<dt>NVME_CMBSZ_CQS_MASK</dt> 
<dd>Mask to get the completion queue support</dd> 
<dt>NVME_CMBSZ_LISTS_MASK</dt> 
<dd>Mask to get the PLP SGL list support</dd> 
<dt>NVME_CMBSZ_RDS_MASK</dt> 
<dd>Mask to get the read data support</dd> 
<dt>NVME_CMBSZ_WDS_MASK</dt> 
<dd>Mask to get the write data support</dd> 
<dt>NVME_CMBSZ_SZU_MASK</dt> 
<dd>Mask to get the size units</dd> 
<dt>NVME_CMBSZ_SZ_MASK</dt> 
<dd>Mask to get the size</dd> 
<dt>NVME_CMBSZ_SZU_4K</dt> 
<dd>4 KiB</dd> 
<dt>NVME_CMBSZ_SZU_64K</dt> 
<dd>64 KiB</dd> 
<dt>NVME_CMBSZ_SZU_1M</dt> 
<dd>1 MiB</dd> 
<dt>NVME_CMBSZ_SZU_16M</dt> 
<dd>16 MiB</dd> 
<dt>NVME_CMBSZ_SZU_256M</dt> 
<dd>256 MiB</dd> 
<dt>NVME_CMBSZ_SZU_4G</dt> 
<dd>4 GiB</dd> 
<dt>NVME_CMBSZ_SZU_64G</dt> 
<dd>64 GiB</dd>
</dl>
