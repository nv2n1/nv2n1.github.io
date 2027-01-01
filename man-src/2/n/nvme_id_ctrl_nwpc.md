---
title: "nvme_id_ctrl_nwpc(2)"
name: "nvme_id_ctrl_nwpc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_nwpc/"
description: "enum nvme_id_ctrl_nwpc – This field indicates the optional namespace write protection capabilities supported by the controller."
---

<p>enum nvme_id_ctrl_nwpc – This field indicates the optional namespace write protection capabilities supported by the controller.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_nwpc { NVME_CTRL_NWPC_WRITE_PROTECT , NVME_CTRL_NWPC_WRITE_PROTECT_POWER_CYCLE , NVME_CTRL_NWPC_WRITE_PROTECT_PERMANENT</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_NWPC_WRITE_PROTECT</dt> 
<dd>If set, then the controller shall support the No Write Protect and Write Protect namespace write protection states and may support the Write Protect Until Power Cycle state and Permanent Write Protect namespace write protection states.</dd> 
<dt>NVME_CTRL_NWPC_WRITE_PROTECT_POWER_CYCLE</dt> 
<dd>If set, then the controller supports the Write Protect Until Power Cycle state.</dd> 
<dt>NVME_CTRL_NWPC_WRITE_PROTECT_PERMANENT</dt> 
<dd>If set, then the controller supports the Permanent Write Protect state.</dd>
</dl>
