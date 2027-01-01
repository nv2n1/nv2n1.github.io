---
title: "nvme_mi_admin_get_log_phy_rx_eom(2)"
name: "nvme_mi_admin_get_log_phy_rx_eom"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_phy_rx_eom/"
description: "nvme_mi_admin_get_log_phy_rx_eom – Retrieve Physical Interface Receiver Eye Opening Measurement Log"
---

<p>nvme_mi_admin_get_log_phy_rx_eom – Retrieve Physical Interface Receiver Eye Opening Measurement Log</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_phy_rx_eom (nvme_mi_ctrl_t ctrl , __u8 lsp , __u16 controller , __u32 len , struct nvme_phy_rx_eom_log *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>lsp</dt> 
<dd>Log specific, controls action and measurement quality</dd> 
<dt>controller</dt> 
<dd>Target controller ID</dd> 
<dt>len</dt> 
<dd>The allocated size, minimum struct nvme_phy_rx_eom_log</dd> 
<dt>log</dt> 
<dd>User address to store the log page</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise</p>
