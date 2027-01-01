---
title: "nvme_st_valid_diag_info(2)"
name: "nvme_st_valid_diag_info"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_st_valid_diag_info/"
description: "enum nvme_st_valid_diag_info – Valid Diagnostic Information"
---

<p>enum nvme_st_valid_diag_info – Valid Diagnostic Information</p> <h2>SYNOPSIS</h2>
<p>enum nvme_st_valid_diag_info { NVME_ST_VALID_DIAG_INFO_NSID , NVME_ST_VALID_DIAG_INFO_FLBA , NVME_ST_VALID_DIAG_INFO_SCT , NVME_ST_VALID_DIAG_INFO_SC</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_ST_VALID_DIAG_INFO_NSID</dt> 
<dd>NSID Valid: if set, then the contents of the Namespace Identifier field are valid.</dd> 
<dt>NVME_ST_VALID_DIAG_INFO_FLBA</dt> 
<dd>FLBA Valid: if set, then the contents of the Failing LBA field are valid.</dd> 
<dt>NVME_ST_VALID_DIAG_INFO_SCT</dt> 
<dd>SCT Valid: if set, then the contents of the Status Code Type field are valid.</dd> 
<dt>NVME_ST_VALID_DIAG_INFO_SC</dt> 
<dd>SC Valid: if set, then the contents of the Status Code field are valid.</dd>
</dl>
