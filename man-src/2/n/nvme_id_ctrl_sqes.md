---
title: "nvme_id_ctrl_sqes(2)"
name: "nvme_id_ctrl_sqes"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_sqes/"
description: "enum nvme_id_ctrl_sqes – Defines the required and maximum Submission Queue entry size when using the NVM Command Set."
---

<p>enum nvme_id_ctrl_sqes – Defines the required and maximum Submission Queue entry size when using the NVM Command Set.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_sqes { NVME_CTRL_SQES_MIN , NVME_CTRL_SQES_MAX</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_SQES_MIN</dt> 
<dd>Mask to get the value of the required Submission Queue Entry size when using the NVM Command Set.</dd> 
<dt>NVME_CTRL_SQES_MAX</dt> 
<dd>Mask to get the value of the maximum Submission Queue entry size when using the NVM Command Set.</dd>
</dl>
