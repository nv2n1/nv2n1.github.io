---
title: "nvme_id_ctrl_hctm(2)"
name: "nvme_id_ctrl_hctm"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_hctm/"
description: "enum nvme_id_ctrl_hctm – Flags indicate the attributes of the host controlled thermal management feature"
---

<p>enum nvme_id_ctrl_hctm – Flags indicate the attributes of the host controlled thermal management feature</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_hctm { NVME_CTRL_HCTMA_HCTM</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_HCTMA_HCTM</dt> 
<dd>then the controller supports host controlled thermal management, and the Set Features command and Get Features command with the Feature Identifier field set to NVME_FEAT_FID_HCTM.</dd>
</dl>
