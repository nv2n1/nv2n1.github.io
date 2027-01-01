---
title: "nvme_psd_ps(2)"
name: "nvme_psd_ps"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_psd_ps/"
description: "enum nvme_psd_ps – Known values for &struct nvme_psd %ips and %aps. Use with nvme_psd_power_scale() to extract the power scale field to match this enum."
---

<p>enum nvme_psd_ps – Known values for &amp;struct nvme_psd %ips and %aps. Use with nvme_psd_power_scale() to extract the power scale field to match this enum.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_psd_ps { NVME_PSD_PS_NOT_REPORTED , NVME_PSD_PS_100_MICRO_WATT , NVME_PSD_PS_10_MILLI_WATT</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_PSD_PS_NOT_REPORTED</dt> 
<dd>Not reported</dd> 
<dt>NVME_PSD_PS_100_MICRO_WATT</dt> 
<dd>0.0001 watt scale</dd> 
<dt>NVME_PSD_PS_10_MILLI_WATT</dt> 
<dd>0.01 watt scale</dd>
</dl>
