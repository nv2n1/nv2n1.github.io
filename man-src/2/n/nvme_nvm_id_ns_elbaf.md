---
title: "nvme_nvm_id_ns_elbaf(2)"
name: "nvme_nvm_id_ns_elbaf"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_nvm_id_ns_elbaf/"
description: "enum nvme_nvm_id_ns_elbaf – This field indicates the extended LBA format"
---

<p>enum nvme_nvm_id_ns_elbaf – This field indicates the extended LBA format</p> <h2>SYNOPSIS</h2>
<p>enum nvme_nvm_id_ns_elbaf { NVME_NVM_ELBAF_STS_MASK , NVME_NVM_ELBAF_PIF_MASK , NVME_NVM_ELBAF_QPIF_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_NVM_ELBAF_STS_MASK</dt> 
<dd>Mask to get the storage tag size used to determine the variable-sized storage tag/reference tag fields</dd> 
<dt>NVME_NVM_ELBAF_PIF_MASK</dt> 
<dd>Mask to get the protection information format for the extended LBA format.</dd> 
<dt>NVME_NVM_ELBAF_QPIF_MASK</dt> 
<dd>Mask to get the Qualified Protection Information Format.</dd>
</dl>
