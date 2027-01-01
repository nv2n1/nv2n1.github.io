---
title: "nvme_id_ctrl_sgls(2)"
name: "nvme_id_ctrl_sgls"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_sgls/"
description: "enum nvme_id_ctrl_sgls – This field indicates if SGLs are supported for the NVM Command Set and the particular SGL types supported."
---

<p>enum nvme_id_ctrl_sgls – This field indicates if SGLs are supported for the NVM Command Set and the particular SGL types supported.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_sgls { NVME_CTRL_SGLS_SUPPORTED , NVME_CTRL_SGLS_KEYED , NVME_CTRL_SGLS_BIT_BUCKET , NVME_CTRL_SGLS_MPTR_BYTE_ALIGNED , NVME_CTRL_SGLS_OVERSIZE , NVME_CTRL_SGLS_MPTR_SGL , NVME_CTRL_SGLS_OFFSET , NVME_CTRL_SGLS_TPORT</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_SGLS_SUPPORTED</dt> 
 
<dt>NVME_CTRL_SGLS_KEYED</dt> 
 
<dt>NVME_CTRL_SGLS_BIT_BUCKET</dt> 
 
<dt>NVME_CTRL_SGLS_MPTR_BYTE_ALIGNED</dt> 
 
<dt>NVME_CTRL_SGLS_OVERSIZE</dt> 
 
<dt>NVME_CTRL_SGLS_MPTR_SGL</dt> 
 
<dt>NVME_CTRL_SGLS_OFFSET</dt> 
 
<dt>NVME_CTRL_SGLS_TPORT</dt> 

</dl>
