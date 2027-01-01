---
title: "nvme_id_ctrl_sanicap(2)"
name: "nvme_id_ctrl_sanicap"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_sanicap/"
description: "enum nvme_id_ctrl_sanicap – Indicates attributes for sanitize operations."
---

<p>enum nvme_id_ctrl_sanicap – Indicates attributes for sanitize operations.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_sanicap { NVME_CTRL_SANICAP_CES , NVME_CTRL_SANICAP_BES , NVME_CTRL_SANICAP_OWS , NVME_CTRL_SANICAP_NDI , NVME_CTRL_SANICAP_NODMMAS</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_SANICAP_CES</dt> 
<dd>Crypto Erase Support. If set, then the controller supports the Crypto Erase sanitize operation.</dd> 
<dt>NVME_CTRL_SANICAP_BES</dt> 
<dd>Block Erase Support. If set, then the controller supports the Block Erase sanitize operation.</dd> 
<dt>NVME_CTRL_SANICAP_OWS</dt> 
<dd>Overwrite Support. If set, then the controller supports the Overwrite sanitize operation.</dd> 
<dt>NVME_CTRL_SANICAP_NDI</dt> 
<dd>No-Deallocate Inhibited. If set and the No- Deallocate Response Mode bit is set, then the controller deallocates after the sanitize operation even if the No-Deallocate After Sanitize bit is set in a Sanitize command.</dd> 
<dt>NVME_CTRL_SANICAP_NODMMAS</dt> 
<dd>No-Deallocate Modifies Media After Sanitize, mask to extract value.</dd>
</dl>
