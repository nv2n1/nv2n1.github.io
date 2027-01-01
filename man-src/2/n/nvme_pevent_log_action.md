---
title: "nvme_pevent_log_action(2)"
name: "nvme_pevent_log_action"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_pevent_log_action/"
description: "enum nvme_pevent_log_action – Persistent Event Log – Action"
---

<p>enum nvme_pevent_log_action – Persistent Event Log - Action</p> <h2>SYNOPSIS</h2>
<p>enum nvme_pevent_log_action { NVME_PEVENT_LOG_READ , NVME_PEVENT_LOG_EST_CTX_AND_READ , NVME_PEVENT_LOG_RELEASE_CTX</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_PEVENT_LOG_READ</dt> 
<dd>Read Log Data</dd> 
<dt>NVME_PEVENT_LOG_EST_CTX_AND_READ</dt> 
<dd>Establish Context and Read Log Data</dd> 
<dt>NVME_PEVENT_LOG_RELEASE_CTX</dt> 
<dd>Release Context</dd>
</dl>
