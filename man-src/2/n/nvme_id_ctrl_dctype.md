---
title: "nvme_id_ctrl_dctype(2)"
name: "nvme_id_ctrl_dctype"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_dctype/"
description: "enum nvme_id_ctrl_dctype – Discovery Controller types"
---

<p>enum nvme_id_ctrl_dctype – Discovery Controller types</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_dctype { NVME_CTRL_DCTYPE_NOT_REPORTED , NVME_CTRL_DCTYPE_DDC , NVME_CTRL_DCTYPE_CDC</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_DCTYPE_NOT_REPORTED</dt> 
<dd>Not reported (I/O, Admin, and pre-TP8010)</dd> 
<dt>NVME_CTRL_DCTYPE_DDC</dt> 
<dd>Direct Discovery controller</dd> 
<dt>NVME_CTRL_DCTYPE_CDC</dt> 
<dd>Central Discovery controller</dd>
</dl>
