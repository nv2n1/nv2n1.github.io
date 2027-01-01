---
title: "nvme_pel_ehai_pit(2)"
name: "nvme_pel_ehai_pit"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_pel_ehai_pit/"
description: "enum nvme_pel_ehai_pit – Persistent Event Header Additional Information – Port Identifier Type"
---

<p>enum nvme_pel_ehai_pit – Persistent Event Header Additional Information - Port Identifier Type</p> <h2>SYNOPSIS</h2>
<p>enum nvme_pel_ehai_pit { NVME_PEL_EHAI_PIT_NOT_REPORTED , NVME_PEL_EHAI_PIT_NSS_PORT , NVME_PEL_EHAI_PIT_NMI_PORT , NVME_PEL_EHAI_PIT_NOT_ASSOCIATED</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_PEL_EHAI_PIT_NOT_REPORTED</dt> 
<dd>PIT not reported and PELPID does not apply</dd> 
<dt>NVME_PEL_EHAI_PIT_NSS_PORT</dt> 
<dd>NVM subsystem port</dd> 
<dt>NVME_PEL_EHAI_PIT_NMI_PORT</dt> 
<dd>NVMe-MI port</dd> 
<dt>NVME_PEL_EHAI_PIT_NOT_ASSOCIATED</dt> 
<dd>Event not associated with any port and PELPID does not apply</dd>
</dl>
