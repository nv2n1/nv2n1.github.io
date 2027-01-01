---
title: "nvme_mi_admin_get_log_mi_cmd_supported_effects(2)"
name: "nvme_mi_admin_get_log_mi_cmd_supported_effects"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_mi_cmd_supported_effects/"
description: "nvme_mi_admin_get_log_mi_cmd_supported_effects – displays the MI Commands Supported by the controller"
---

<p>nvme_mi_admin_get_log_mi_cmd_supported_effects – displays the MI Commands Supported by the controller</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_mi_cmd_supported_effects (nvme_mi_ctrl_t ctrl , bool rae , struct nvme_mi_cmd_supported_effects_log *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>log</dt> 
<dd>MI Command Supported and Effects data structure</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
