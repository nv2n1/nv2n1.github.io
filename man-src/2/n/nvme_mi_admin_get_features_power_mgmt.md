---
title: "nvme_mi_admin_get_features_power_mgmt(2)"
name: "nvme_mi_admin_get_features_power_mgmt"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_features_power_mgmt/"
description: "nvme_mi_admin_get_features_power_mgmt – Get power management feature"
---

<p>nvme_mi_admin_get_features_power_mgmt – Get power management feature</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_features_power_mgmt (nvme_mi_ctrl_t ctrl , enum nvme_get_features_sel sel , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to send command to</dd> 
<dt>sel</dt> 
<dd>Select which type of attribute to return, see <i>enum nvme_get_features_sel</i></dd> 
<dt>result</dt> 
<dd>The feature data is returned in this argument</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
