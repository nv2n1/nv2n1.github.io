---
title: "nvme_eg_critical_warning_flags(2)"
name: "nvme_eg_critical_warning_flags"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_eg_critical_warning_flags/"
description: "enum nvme_eg_critical_warning_flags – Endurance Group Information Log – Critical Warning"
---

<p>enum nvme_eg_critical_warning_flags – Endurance Group Information Log - Critical Warning</p> <h2>SYNOPSIS</h2>
<p>enum nvme_eg_critical_warning_flags { NVME_EG_CRITICAL_WARNING_SPARE , NVME_EG_CRITICAL_WARNING_DEGRADED , NVME_EG_CRITICAL_WARNING_READ_ONLY</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_EG_CRITICAL_WARNING_SPARE</dt> 
<dd>Available spare capacity of the Endurance Group has fallen below the threshold</dd> 
<dt>NVME_EG_CRITICAL_WARNING_DEGRADED</dt> 
<dd>Endurance Group reliability has been degraded</dd> 
<dt>NVME_EG_CRITICAL_WARNING_READ_ONLY</dt> 
<dd>Endurance Group have been placed in read only mode</dd>
</dl>
