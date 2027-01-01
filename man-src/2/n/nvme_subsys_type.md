---
title: "nvme_subsys_type(2)"
name: "nvme_subsys_type"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_subsys_type/"
description: "enum nvme_subsys_type – Type of the NVM subsystem."
---

<p>enum nvme_subsys_type – Type of the NVM subsystem.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_subsys_type { NVME_NQN_DISC , NVME_NQN_NVME , NVME_NQN_CURR</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_NQN_DISC</dt> 
<dd>Discovery type target subsystem. Describes a referral to another Discovery Service composed of Discovery controllers that provide additional discovery records. Multiple Referral entries may be reported for each Discovery Service (if that Discovery Service has multiple NVM subsystem ports or supports multiple protocols).</dd> 
<dt>NVME_NQN_NVME</dt> 
<dd>NVME type target subsystem. Describes an NVM subsystem whose controllers may have attached namespaces (an NVM subsystem that is not composed of Discovery controllers). Multiple NVM Subsystem entries may be reported for each NVM subsystem if that NVM subsystem has multiple NVM subsystem ports.</dd> 
<dt>NVME_NQN_CURR</dt> 
<dd>Current Discovery type target subsystem. Describes this Discovery subsystem (the Discovery Service that contains the controller processing the Get Log Page command). Multiple Current Discovery Subsystem entries may be reported for this Discovery subsystem if the current Discovery subsystem has multiple NVM subsystem ports.</dd>
</dl>
