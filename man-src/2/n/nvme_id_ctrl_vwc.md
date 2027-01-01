---
title: "nvme_id_ctrl_vwc(2)"
name: "nvme_id_ctrl_vwc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_vwc/"
description: "enum nvme_id_ctrl_vwc – Volatile write cache"
---

<p>enum nvme_id_ctrl_vwc – Volatile write cache</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_vwc { NVME_CTRL_VWC_PRESENT , NVME_CTRL_VWC_FLUSH</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_VWC_PRESENT</dt> 
<dd>If set, indicates a volatile write cache is present. If a volatile write cache is present, then the host controls whether the volatile write cache is enabled with a Set Features command specifying the value NVME_FEAT_FID_VOLATILE_WC.</dd> 
<dt>NVME_CTRL_VWC_FLUSH</dt> 
<dd>Mask to get the value of the flush command behavior.</dd>
</dl>
