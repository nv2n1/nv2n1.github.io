---
title: "nvme_get_ctrl_telemetry(2)"
name: "nvme_get_ctrl_telemetry"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_ctrl_telemetry/"
description: "nvme_get_ctrl_telemetry – Get controller telemetry log"
---

<p>nvme_get_ctrl_telemetry – Get controller telemetry log</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_ctrl_telemetry (int fd , bool rae , struct nvme_telemetry_log **log , enum nvme_telemetry_da da , size_t *size );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>log</dt> 
<dd>On success, set to the value of the allocated and retrieved log.</dd> 
<dt>da</dt> 
<dd>Log page data area, valid values: <i>enum nvme_telemetry_da</i></dd> 
<dt>size</dt> 
<dd>Ptr to the telemetry log size, so it can be returned</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The total size allocated can be calculated as: (nvme_telemetry_log da size + 1) * NVME_LOG_TELEM_BLOCK_SIZE.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
