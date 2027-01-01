---
title: "nvme_get_telemetry_max(2)"
name: "nvme_get_telemetry_max"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_telemetry_max/"
description: "nvme_get_telemetry_max – Get telemetry limits"
---

<p>nvme_get_telemetry_max – Get telemetry limits</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_telemetry_max (int fd , enum nvme_telemetry_da *da , size_t *max_data_tx );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>da</dt> 
<dd>On success return max supported data area</dd> 
<dt>max_data_tx</dt> 
<dd>On success set to max transfer chunk supported by the controller</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
