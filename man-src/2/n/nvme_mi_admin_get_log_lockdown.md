---
title: "nvme_mi_admin_get_log_lockdown(2)"
name: "nvme_mi_admin_get_log_lockdown"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_lockdown/"
description: "nvme_mi_admin_get_log_lockdown – Retrieve lockdown Log"
---

<p>nvme_mi_admin_get_log_lockdown – Retrieve lockdown Log</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_lockdown (nvme_mi_ctrl_t ctrl , __u8 cnscp , struct nvme_lockdown_log *lockdown_log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>cnscp</dt> 
<dd>Contents and Scope of Command and Feature Identifier Lists</dd> 
<dt>lockdown_log</dt> 
<dd>Buffer to store the lockdown log</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
