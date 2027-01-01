---
title: "nvme_pmrmsc(2)"
name: "nvme_pmrmsc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_pmrmsc/"
description: "enum nvme_pmrmsc – This field indicates the persistent memory region memory space control"
---

<p>enum nvme_pmrmsc – This field indicates the persistent memory region memory space control</p> <h2>SYNOPSIS</h2>
<p>enum nvme_pmrmsc { NVME_PMRMSC_CMSE_SHIFT , NVME_PMRMSC_CBA_SHIFT , NVME_PMRMSC_CMSE_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_PMRMSC_CMSE_SHIFT</dt> 
<dd>Shift amount to get the controller memory space enable</dd> 
<dt>NVME_PMRMSC_CBA_SHIFT</dt> 
<dd>Shift amount to get the controller base address</dd> 
<dt>NVME_PMRMSC_CMSE_MASK</dt> 
<dd>Mask to get the controller memory space enable</dd>
</dl>
