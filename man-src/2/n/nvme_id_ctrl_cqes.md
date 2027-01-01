---
title: "nvme_id_ctrl_cqes(2)"
name: "nvme_id_ctrl_cqes"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_cqes/"
description: "enum nvme_id_ctrl_cqes – Defines the required and maximum Completion Queue entry size when using the NVM Command Set."
---

<p>enum nvme_id_ctrl_cqes – Defines the required and maximum Completion Queue entry size when using the NVM Command Set.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_cqes { NVME_CTRL_CQES_MIN , NVME_CTRL_CQES_MAX</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_CQES_MIN</dt> 
<dd>Mask to get the value of the required Completion Queue Entry size when using the NVM Command Set.</dd> 
<dt>NVME_CTRL_CQES_MAX</dt> 
<dd>Mask to get the value of the maximum Completion Queue entry size when using the NVM Command Set.</dd>
</dl>
