---
title: "nvme_st_code(2)"
name: "nvme_st_code"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_st_code/"
description: "enum nvme_st_code – Self-test Code value"
---

<p>enum nvme_st_code – Self-test Code value</p> <h2>SYNOPSIS</h2>
<p>enum nvme_st_code { NVME_ST_CODE_RESERVED , NVME_ST_CODE_SHORT , NVME_ST_CODE_EXTENDED , NVME_ST_CODE_HOST_INIT , NVME_ST_CODE_VS , NVME_ST_CODE_ABORT , NVME_ST_CODE_SHIFT</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_ST_CODE_RESERVED</dt> 
<dd>Reserved.</dd> 
<dt>NVME_ST_CODE_SHORT</dt> 
<dd>Short device self-test operation.</dd> 
<dt>NVME_ST_CODE_EXTENDED</dt> 
<dd>Extended device self-test operation.</dd> 
<dt>NVME_ST_CODE_HOST_INIT</dt> 
<dd>Host-Initiated Refresh operation.</dd> 
<dt>NVME_ST_CODE_VS</dt> 
<dd>Vendor specific.</dd> 
<dt>NVME_ST_CODE_ABORT</dt> 
<dd>Abort device self-test operation.</dd> 
<dt>NVME_ST_CODE_SHIFT</dt> 
<dd>Shift amount to get the code value from the <i>struct nvme_st_result</i>.dsts field.</dd>
</dl>
