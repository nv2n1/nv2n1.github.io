---
title: "nvme_mi_mi_subsystem_health_status_poll(2)"
name: "nvme_mi_mi_subsystem_health_status_poll"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_mi_subsystem_health_status_poll/"
description: "nvme_mi_mi_subsystem_health_status_poll – Read the Subsystem Health Data Structure from the NVM subsystem"
---

<p>nvme_mi_mi_subsystem_health_status_poll – Read the Subsystem Health Data Structure from the NVM subsystem</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_mi_subsystem_health_status_poll (nvme_mi_ep_t ep , bool clear , struct nvme_mi_nvm_ss_health_status *nshds );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ep</dt> 
<dd>endpoint for MI communication</dd> 
<dt>clear</dt> 
<dd>flag to clear the Composite Controller Status state</dd> 
<dt>nshds</dt> 
<dd>subsystem health status data to populate</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieves the Subsystem Health Data Structure into <i>nshds</i>. If <i>clear</i> is set, requests that the Composite Controller Status bits are cleared after the read. See NVMe-MI section 5.6 for details on the CCS bits.</p>
<p>See <i>struct nvme_mi_nvm_ss_health_status</i>.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise..</p>
