---
title: "nvme_mi_admin_get_log_cmd_effects(2)"
name: "nvme_mi_admin_get_log_cmd_effects"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_cmd_effects/"
description: "nvme_mi_admin_get_log_cmd_effects – Retrieve nvme command effects log"
---

<p>nvme_mi_admin_get_log_cmd_effects – Retrieve nvme command effects log</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_cmd_effects (nvme_mi_ctrl_t ctrl , enum nvme_csi csi , struct nvme_cmd_effects_log *effects_log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>csi</dt> 
<dd>Command Set Identifier</dd> 
<dt>effects_log</dt> 
<dd>User address to store the effects log</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This log page describes the commands that the controller supports and the effects of those commands on the state of the NVM subsystem.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
