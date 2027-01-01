---
title: "nvme_id_ctrl_avscc(2)"
name: "nvme_id_ctrl_avscc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_avscc/"
description: "enum nvme_id_ctrl_avscc – Flags indicating the configuration settings for Admin Vendor Specific command handling."
---

<p>enum nvme_id_ctrl_avscc – Flags indicating the configuration settings for Admin Vendor Specific command handling.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_avscc { NVME_CTRL_AVSCC_AVS</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_AVSCC_AVS</dt> 
<dd>If set, all Admin Vendor Specific Commands use the optional vendor specific command format with NDT and NDM fields.</dd>
</dl>
