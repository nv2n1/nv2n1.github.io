---
title: "nvme_ae_info_css_nvm(2)"
name: "nvme_ae_info_css_nvm"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ae_info_css_nvm/"
description: "enum nvme_ae_info_css_nvm – Asynchronous Event Information – I/O Command Specific Status"
---

<p>enum nvme_ae_info_css_nvm – Asynchronous Event Information - I/O Command Specific Status</p> <h2>SYNOPSIS</h2>
<p>enum nvme_ae_info_css_nvm { NVME_AER_CSS_NVM_RESERVATION , NVME_AER_CSS_NVM_SANITIZE_COMPLETED , NVME_AER_CSS_NVM_UNEXPECTED_SANITIZE_DEALLOC</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_AER_CSS_NVM_RESERVATION</dt> 
<dd>Reservation Log Page Available</dd> 
<dt>NVME_AER_CSS_NVM_SANITIZE_COMPLETED</dt> 
<dd>Sanitize Operation Completed</dd> 
<dt>NVME_AER_CSS_NVM_UNEXPECTED_SANITIZE_DEALLOC</dt> 
<dd>Sanitize Operation Completed With Unexpected Deallocation</dd>
</dl>
