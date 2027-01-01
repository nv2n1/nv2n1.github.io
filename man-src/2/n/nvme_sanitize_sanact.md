---
title: "nvme_sanitize_sanact(2)"
name: "nvme_sanitize_sanact"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_sanitize_sanact/"
description: "enum nvme_sanitize_sanact – Sanitize Action"
---

<p>enum nvme_sanitize_sanact – Sanitize Action</p> <h2>SYNOPSIS</h2>
<p>enum nvme_sanitize_sanact { NVME_SANITIZE_SANACT_EXIT_FAILURE , NVME_SANITIZE_SANACT_START_BLOCK_ERASE , NVME_SANITIZE_SANACT_START_OVERWRITE , NVME_SANITIZE_SANACT_START_CRYPTO_ERASE , NVME_SANITIZE_SANACT_EXIT_MEDIA_VERIF</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_SANITIZE_SANACT_EXIT_FAILURE</dt> 
<dd>Exit Failure Mode.</dd> 
<dt>NVME_SANITIZE_SANACT_START_BLOCK_ERASE</dt> 
<dd>Start a Block Erase sanitize operation.</dd> 
<dt>NVME_SANITIZE_SANACT_START_OVERWRITE</dt> 
<dd>Start an Overwrite sanitize operation.</dd> 
<dt>NVME_SANITIZE_SANACT_START_CRYPTO_ERASE</dt> 
<dd>Start a Crypto Erase sanitize operation.</dd> 
<dt>NVME_SANITIZE_SANACT_EXIT_MEDIA_VERIF</dt> 
<dd>Exit Media Verification State</dd>
</dl>
