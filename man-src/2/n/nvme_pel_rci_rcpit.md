---
title: "nvme_pel_rci_rcpit(2)"
name: "nvme_pel_rci_rcpit"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_pel_rci_rcpit/"
description: "enum nvme_pel_rci_rcpit – Persistent Event Log Reporting Context – Port Identifier Type"
---

<p>enum nvme_pel_rci_rcpit – Persistent Event Log Reporting Context - Port Identifier Type</p> <h2>SYNOPSIS</h2>
<p>enum nvme_pel_rci_rcpit { NVME_PEL_RCI_RCPIT_NOT_EXIST , NVME_PEL_RCI_RCPIT_EST_PORT , NVME_PEL_RCI_RCPIT_EST_ME</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_PEL_RCI_RCPIT_NOT_EXIST</dt> 
<dd>Does not already exist</dd> 
<dt>NVME_PEL_RCI_RCPIT_EST_PORT</dt> 
<dd>Established by an NVM subsystem port</dd> 
<dt>NVME_PEL_RCI_RCPIT_EST_ME</dt> 
<dd>Established by a Management Endpoint</dd>
</dl>
