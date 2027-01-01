---
title: "nvme_mi_config_smbus_freq(2)"
name: "nvme_mi_config_smbus_freq"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_config_smbus_freq/"
description: "enum nvme_mi_config_smbus_freq – SMBus/I2C frequency values"
---

<p>enum nvme_mi_config_smbus_freq – SMBus/I2C frequency values</p> <h2>SYNOPSIS</h2>
<p>enum nvme_mi_config_smbus_freq { NVME_MI_CONFIG_SMBUS_FREQ_100kHz , NVME_MI_CONFIG_SMBUS_FREQ_400kHz , NVME_MI_CONFIG_SMBUS_FREQ_1MHz</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_MI_CONFIG_SMBUS_FREQ_100kHz</dt> 
<dd>100kHz</dd> 
<dt>NVME_MI_CONFIG_SMBUS_FREQ_400kHz</dt> 
<dd>400kHz</dd> 
<dt>NVME_MI_CONFIG_SMBUS_FREQ_1MHz</dt> 
<dd>1MHz</dd>
</dl> <h2>Description</h2>
<p>Values used in the SMBus Frequency device configuration. See &amp;<b>nvme_mi_mi_config_get_smbus_freq</b> and &amp;<b>nvme_mi_mi_config_set_smbus_freq</b>.</p>
