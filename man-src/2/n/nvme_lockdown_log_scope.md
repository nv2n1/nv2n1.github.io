---
title: "nvme_lockdown_log_scope(2)"
name: "nvme_lockdown_log_scope"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lockdown_log_scope/"
description: "enum nvme_lockdown_log_scope – lockdown log page scope attributes"
---

<p>enum nvme_lockdown_log_scope – lockdown log page scope attributes</p> <h2>SYNOPSIS</h2>
<p>enum nvme_lockdown_log_scope { NVME_LOCKDOWN_ADMIN_CMD , NVME_LOCKDOWN_FEATURE_ID , NVME_LOCKDOWN_MI_CMD_SET , NVME_LOCKDOWN_PCI_CMD_SET</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_LOCKDOWN_ADMIN_CMD</dt> 
<dd>Scope value for Admin commandS</dd> 
<dt>NVME_LOCKDOWN_FEATURE_ID</dt> 
<dd>Scope value for Feature ID</dd> 
<dt>NVME_LOCKDOWN_MI_CMD_SET</dt> 
<dd>Scope value for Management Interface commands</dd> 
<dt>NVME_LOCKDOWN_PCI_CMD_SET</dt> 
<dd>Scope value for PCI commands</dd>
</dl>
