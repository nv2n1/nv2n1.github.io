---
title: "nvme_mi_admin_get_log_create_telemetry_host_mcda(2)"
name: "nvme_mi_admin_get_log_create_telemetry_host_mcda"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_create_telemetry_host_mcda/"
description: "nvme_mi_admin_get_log_create_telemetry_host_mcda – Create host telemetry log"
---

<p>nvme_mi_admin_get_log_create_telemetry_host_mcda – Create host telemetry log</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_create_telemetry_host_mcda (nvme_mi_ctrl_t ctrl , enum nvme_telemetry_da mcda , struct nvme_telemetry_log *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>mcda</dt> 
<dd>Maximum Created Data Area</dd> 
<dt>log</dt> 
<dd>Userspace address of the log payload</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
