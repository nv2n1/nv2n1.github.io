---
title: "nvme_mi_admin_get_log_create_telemetry_host(2)"
name: "nvme_mi_admin_get_log_create_telemetry_host"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_create_telemetry_host/"
description: "nvme_mi_admin_get_log_create_telemetry_host – Create host telemetry log"
---

<p>nvme_mi_admin_get_log_create_telemetry_host – Create host telemetry log</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_create_telemetry_host (nvme_mi_ctrl_t ctrl , struct nvme_telemetry_log *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>log</dt> 
<dd>Userspace address of the log payload</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
