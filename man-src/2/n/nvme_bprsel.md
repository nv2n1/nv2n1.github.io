---
title: "nvme_bprsel(2)"
name: "nvme_bprsel"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_bprsel/"
description: "enum nvme_bprsel – This field indicates the boot partition read select"
---

<p>enum nvme_bprsel – This field indicates the boot partition read select</p> <h2>SYNOPSIS</h2>
<p>enum nvme_bprsel { NVME_BPRSEL_BPRSZ_SHIFT , NVME_BPRSEL_BPROF_SHIFT , NVME_BPRSEL_BPID_SHIFT , NVME_BPRSEL_BPRSZ_MASK , NVME_BPRSEL_BPROF_MASK , NVME_BPRSEL_BPID_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_BPRSEL_BPRSZ_SHIFT</dt> 
<dd>Shift amount to get the boot partition read size</dd> 
<dt>NVME_BPRSEL_BPROF_SHIFT</dt> 
<dd>Shift amount to get the boot partition read offset</dd> 
<dt>NVME_BPRSEL_BPID_SHIFT</dt> 
<dd>Shift amount to get the boot partition identifier</dd> 
<dt>NVME_BPRSEL_BPRSZ_MASK</dt> 
<dd>Mask to get the boot partition read size</dd> 
<dt>NVME_BPRSEL_BPROF_MASK</dt> 
<dd>Mask to get the boot partition read offset</dd> 
<dt>NVME_BPRSEL_BPID_MASK</dt> 
<dd>Mask to get the boot partition identifier</dd>
</dl>
