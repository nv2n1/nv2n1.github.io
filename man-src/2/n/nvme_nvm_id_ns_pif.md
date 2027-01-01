---
title: "nvme_nvm_id_ns_pif(2)"
name: "nvme_nvm_id_ns_pif"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_nvm_id_ns_pif/"
description: "enum nvme_nvm_id_ns_pif – This field indicates the type of the Protection Information Format"
---

<p>enum nvme_nvm_id_ns_pif – This field indicates the type of the Protection Information Format</p> <h2>SYNOPSIS</h2>
<p>enum nvme_nvm_id_ns_pif { NVME_NVM_PIF_16B_GUARD , NVME_NVM_PIF_32B_GUARD , NVME_NVM_PIF_64B_GUARD , NVME_NVM_PIF_QTYPE</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_NVM_PIF_16B_GUARD</dt> 
<dd>16-bit Guard Protection Information Format</dd> 
<dt>NVME_NVM_PIF_32B_GUARD</dt> 
<dd>32-bit Guard Protection Information Format</dd> 
<dt>NVME_NVM_PIF_64B_GUARD</dt> 
<dd>64-bit Guard Protection Information Format</dd> 
<dt>NVME_NVM_PIF_QTYPE</dt> 
<dd>If Qualified Protection Information Format Supports and Protection Information Format is set to 3, then protection information format is taken from Qualified Protection Information Format field.</dd>
</dl>
