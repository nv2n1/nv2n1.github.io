---
title: "nvme_lbart(2)"
name: "nvme_lbart"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lbart/"
description: "enum nvme_lbart – LBA Range Type – Data Structure Entry"
---

<p>enum nvme_lbart – LBA Range Type - Data Structure Entry</p> <h2>SYNOPSIS</h2>
<p>enum nvme_lbart { NVME_LBART_TYPE_GP , NVME_LBART_TYPE_FS , NVME_LBART_TYPE_RAID , NVME_LBART_TYPE_CACHE , NVME_LBART_TYPE_SWAP , NVME_LBART_ATTRIB_TEMP , NVME_LBART_ATTRIB_HIDE</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_LBART_TYPE_GP</dt> 
<dd>General Purpose</dd> 
<dt>NVME_LBART_TYPE_FS</dt> 
<dd>Filesystem</dd> 
<dt>NVME_LBART_TYPE_RAID</dt> 
<dd>RAID</dd> 
<dt>NVME_LBART_TYPE_CACHE</dt> 
<dd>Cache</dd> 
<dt>NVME_LBART_TYPE_SWAP</dt> 
<dd>Page / swap file</dd> 
<dt>NVME_LBART_ATTRIB_TEMP</dt> 
<dd>Temp</dd> 
<dt>NVME_LBART_ATTRIB_HIDE</dt> 
<dd>Hidden</dd>
</dl>
