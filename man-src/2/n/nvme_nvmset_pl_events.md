---
title: "nvme_nvmset_pl_events(2)"
name: "nvme_nvmset_pl_events"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_nvmset_pl_events/"
description: "enum nvme_nvmset_pl_events – Predictable Latency Per NVM Set Log – Event Type"
---

<p>enum nvme_nvmset_pl_events – Predictable Latency Per NVM Set Log - Event Type</p> <h2>SYNOPSIS</h2>
<p>enum nvme_nvmset_pl_events { NVME_NVMSET_PL_EVENT_DTWIN_READ_WARN , NVME_NVMSET_PL_EVENT_DTWIN_WRITE_WARN , NVME_NVMSET_PL_EVENT_DTWIN_TIME_WARN , NVME_NVMSET_PL_EVENT_DTWIN_EXCEEDED , NVME_NVMSET_PL_EVENT_DTWIN_EXCURSION</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_NVMSET_PL_EVENT_DTWIN_READ_WARN</dt> 
<dd>DTWIN Reads Warning</dd> 
<dt>NVME_NVMSET_PL_EVENT_DTWIN_WRITE_WARN</dt> 
<dd>DTWIN Writes Warning</dd> 
<dt>NVME_NVMSET_PL_EVENT_DTWIN_TIME_WARN</dt> 
<dd>DTWIN Time Warning</dd> 
<dt>NVME_NVMSET_PL_EVENT_DTWIN_EXCEEDED</dt> 
<dd>Autonomous transition from DTWIN to NDWIN due to typical or maximum value exceeded</dd> 
<dt>NVME_NVMSET_PL_EVENT_DTWIN_EXCURSION</dt> 
<dd>Autonomous transition from DTWIN to NDWIN due to Deterministic Excursion</dd>
</dl>
