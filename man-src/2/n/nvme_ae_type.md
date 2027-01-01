---
title: "nvme_ae_type(2)"
name: "nvme_ae_type"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ae_type/"
description: "enum nvme_ae_type – Asynchronous Event Type"
---

<p>enum nvme_ae_type – Asynchronous Event Type</p> <h2>SYNOPSIS</h2>
<p>enum nvme_ae_type { NVME_AER_ERROR , NVME_AER_SMART , NVME_AER_NOTICE , NVME_AER_IMMEDIATE , NVME_AER_ONESHOT , NVME_AER_CSS , NVME_AER_VS</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_AER_ERROR</dt> 
<dd>Error event</dd> 
<dt>NVME_AER_SMART</dt> 
<dd>SMART / Health Status event</dd> 
<dt>NVME_AER_NOTICE</dt> 
<dd>Notice event</dd> 
<dt>NVME_AER_IMMEDIATE</dt> 
<dd>Immediate</dd> 
<dt>NVME_AER_ONESHOT</dt> 
<dd>One-Shot</dd> 
<dt>NVME_AER_CSS</dt> 
<dd>NVM Command Set Specific events</dd> 
<dt>NVME_AER_VS</dt> 
<dd>Vendor Specific event</dd>
</dl>
