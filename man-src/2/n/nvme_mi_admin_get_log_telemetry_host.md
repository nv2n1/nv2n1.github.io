---
title: "nvme_mi_admin_get_log_telemetry_host(2)"
name: "nvme_mi_admin_get_log_telemetry_host"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_telemetry_host/"
description: "nvme_mi_admin_get_log_telemetry_host – Get Telemetry Host-Initiated log page"
---

<p>nvme_mi_admin_get_log_telemetry_host – Get Telemetry Host-Initiated log page</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_telemetry_host (nvme_mi_ctrl_t ctrl , __u64 offset , __u32 len , void *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>offset</dt> 
<dd>Offset into the telemetry data</dd> 
<dt>len</dt> 
<dd>Length of provided user buffer to hold the log data in bytes</dd> 
<dt>log</dt> 
<dd>User address for log page data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieves the Telemetry Host-Initiated log page at the requested offset using the previously existing capture.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
