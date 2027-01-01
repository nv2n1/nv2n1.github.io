---
title: "nvme_id_ctrl_dsto(2)"
name: "nvme_id_ctrl_dsto"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_dsto/"
description: "enum nvme_id_ctrl_dsto – Flags indicating the optional Device Self-test command or operation behaviors supported by the controller or NVM subsystem."
---

<p>enum nvme_id_ctrl_dsto – Flags indicating the optional Device Self-test command or operation behaviors supported by the controller or NVM subsystem.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_dsto { NVME_CTRL_DSTO_SDSO_SHIFT , NVME_CTRL_DSTO_HIRS_SHIFT , NVME_CTRL_DSTO_SDSO_MASK , NVME_CTRL_DSTO_HIRS_MASK , NVME_CTRL_DSTO_ONE_DST , NVME_CTRL_DSTO_HIRS</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_DSTO_SDSO_SHIFT</dt> 
<dd>Shift amount to get the value of Single Device Self-test Operation from Device Self-test Options field.</dd> 
<dt>NVME_CTRL_DSTO_HIRS_SHIFT</dt> 
<dd>Shift amount to get the value of Host-Initiated Refresh Support from Device Self-test Options field.</dd> 
<dt>NVME_CTRL_DSTO_SDSO_MASK</dt> 
<dd>Mask to get the value of Single Device Self-test Operation</dd> 
<dt>NVME_CTRL_DSTO_HIRS_MASK</dt> 
<dd>Mask to get the value of Host-Initiated Refresh Support</dd> 
<dt>NVME_CTRL_DSTO_ONE_DST</dt> 
<dd>If set, then the NVM subsystem supports only one device self-test operation in progress at a time. If cleared, then the NVM subsystem supports one device self-test operation per controller at a time.</dd> 
<dt>NVME_CTRL_DSTO_HIRS</dt> 
<dd>If set, then the controller supports the Host-Initiated Refresh capability.</dd>
</dl>
