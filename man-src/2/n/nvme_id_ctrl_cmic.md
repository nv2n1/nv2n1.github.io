---
title: "nvme_id_ctrl_cmic(2)"
name: "nvme_id_ctrl_cmic"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_cmic/"
description: "enum nvme_id_ctrl_cmic – Controller Multipath IO and Namespace Sharing Capabilities of the controller and NVM subsystem."
---

<p>enum nvme_id_ctrl_cmic – Controller Multipath IO and Namespace Sharing Capabilities of the controller and NVM subsystem.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_cmic { NVME_CTRL_CMIC_MULTI_PORT , NVME_CTRL_CMIC_MULTI_CTRL , NVME_CTRL_CMIC_MULTI_SRIOV , NVME_CTRL_CMIC_MULTI_ANA_REPORTING</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_CMIC_MULTI_PORT</dt> 
<dd>If set, then the NVM subsystem may contain more than one NVM subsystem port, otherwise the NVM subsystem contains only a single NVM subsystem port.</dd> 
<dt>NVME_CTRL_CMIC_MULTI_CTRL</dt> 
<dd>If set, then the NVM subsystem may contain two or more controllers, otherwise the NVM subsystem contains only a single controller. An NVM subsystem that contains multiple controllers may be used by multiple hosts, or may provide multiple paths for a single host.</dd> 
<dt>NVME_CTRL_CMIC_MULTI_SRIOV</dt> 
<dd>If set, then the controller is associated with an SR-IOV Virtual Function, otherwise it is associated with a PCI Function or a Fabrics connection.</dd> 
<dt>NVME_CTRL_CMIC_MULTI_ANA_REPORTING</dt> 
<dd>If set, then the NVM subsystem supports Asymmetric Namespace Access Reporting.</dd>
</dl>
