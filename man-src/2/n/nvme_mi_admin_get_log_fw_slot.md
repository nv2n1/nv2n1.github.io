---
title: "nvme_mi_admin_get_log_fw_slot(2)"
name: "nvme_mi_admin_get_log_fw_slot"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_fw_slot/"
description: "nvme_mi_admin_get_log_fw_slot – Retrieves the controller firmware log"
---

<p>nvme_mi_admin_get_log_fw_slot – Retrieves the controller firmware log</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_fw_slot (nvme_mi_ctrl_t ctrl , bool rae , struct nvme_firmware_slot *fw_log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>fw_log</dt> 
<dd>User address to store the log page</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This log page describes the firmware revision stored in each firmware slot supported. The firmware revision is indicated as an ASCII string. The log page also indicates the active slot number.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
