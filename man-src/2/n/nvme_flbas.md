---
title: "nvme_flbas(2)"
name: "nvme_flbas"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_flbas/"
description: "enum nvme_flbas – This field indicates the formatted LBA size"
---

<p>enum nvme_flbas – This field indicates the formatted LBA size</p> <h2>SYNOPSIS</h2>
<p>enum nvme_flbas { NVME_FLBAS_LOWER_SHIFT , NVME_FLBAS_META_EXT_SHIFT , NVME_FLBAS_HIGHER_SHIFT , NVME_FLBAS_LOWER_MASK , NVME_FLBAS_META_EXT_MASK , NVME_FLBAS_HIGHER_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_FLBAS_LOWER_SHIFT</dt> 
<dd>Shift amount to get the format index least significant 4 bits</dd> 
<dt>NVME_FLBAS_META_EXT_SHIFT</dt> 
<dd>Shift amount to get the metadata transferred</dd> 
<dt>NVME_FLBAS_HIGHER_SHIFT</dt> 
<dd>Shift amount to get the format index most significant 2 bits</dd> 
<dt>NVME_FLBAS_LOWER_MASK</dt> 
<dd>Mask to get the format index least significant 4 bits</dd> 
<dt>NVME_FLBAS_META_EXT_MASK</dt> 
<dd>Mask to get the metadata transferred</dd> 
<dt>NVME_FLBAS_HIGHER_MASK</dt> 
<dd>Mask to get the format index most significant 2 bits</dd>
</dl>
