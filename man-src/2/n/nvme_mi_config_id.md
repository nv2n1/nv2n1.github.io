---
title: "nvme_mi_config_id(2)"
name: "nvme_mi_config_id"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_config_id/"
description: "enum nvme_mi_config_id – NVMe-MI Configuration identifier."
---

<p>enum nvme_mi_config_id – NVMe-MI Configuration identifier.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_mi_config_id { NVME_MI_CONFIG_SMBUS_FREQ , NVME_MI_CONFIG_HEALTH_STATUS_CHANGE , NVME_MI_CONFIG_MCTP_MTU , NVME_MI_CONFIG_AE</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_MI_CONFIG_SMBUS_FREQ</dt> 
<dd>Current SMBus/I2C frequency</dd> 
<dt>NVME_MI_CONFIG_HEALTH_STATUS_CHANGE</dt> 
<dd>Health Status change - used to clear health status bits in CCS bits of status poll. Only for Set ops.</dd> 
<dt>NVME_MI_CONFIG_MCTP_MTU</dt> 
<dd>MCTP maximum transmission unit size of port specified in dw 0</dd> 
<dt>NVME_MI_CONFIG_AE</dt> 
<dd>Asynchronous Events configuration Configuration parameters for the MI Get/Set Configuration commands.</dd>
</dl> <h2>Description</h2>
<p>See &amp;<b>nvme_mi_mi_config_get</b> and &amp;<b>nvme_mi_config_set</b>.</p>
