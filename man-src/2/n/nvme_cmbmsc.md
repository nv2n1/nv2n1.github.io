---
title: "nvme_cmbmsc(2)"
name: "nvme_cmbmsc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_cmbmsc/"
description: "enum nvme_cmbmsc – This field indicates the controller memory buffer memory space control"
---

<p>enum nvme_cmbmsc – This field indicates the controller memory buffer memory space control</p> <h2>SYNOPSIS</h2>
<p>enum nvme_cmbmsc { NVME_CMBMSC_CRE_SHIFT , NVME_CMBMSC_CMSE_SHIFT , NVME_CMBMSC_CBA_SHIFT , NVME_CMBMSC_CRE_MASK , NVME_CMBMSC_CMSE_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CMBMSC_CRE_SHIFT</dt> 
<dd>Shift amount to get the capabilities registers enabled</dd> 
<dt>NVME_CMBMSC_CMSE_SHIFT</dt> 
<dd>Shift amount to get the controller memory space enable</dd> 
<dt>NVME_CMBMSC_CBA_SHIFT</dt> 
<dd>Shift amount to get the controller base address</dd> 
<dt>NVME_CMBMSC_CRE_MASK</dt> 
<dd>Mask to get the capabilities registers enabled</dd> 
<dt>NVME_CMBMSC_CMSE_MASK</dt> 
<dd>Mask to get the controller memory space enable</dd>
</dl>
