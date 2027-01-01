---
title: "nvme_id_ns_dps(2)"
name: "nvme_id_ns_dps"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ns_dps/"
description: "enum nvme_id_ns_dps – This field indicates the Type settings for the end-to-end data protection feature."
---

<p>enum nvme_id_ns_dps – This field indicates the Type settings for the end-to-end data protection feature.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ns_dps { NVME_NS_DPS_PI_NONE , NVME_NS_DPS_PI_TYPE1 , NVME_NS_DPS_PI_TYPE2 , NVME_NS_DPS_PI_TYPE3 , NVME_NS_DPS_PI_MASK , NVME_NS_DPS_PI_FIRST</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_NS_DPS_PI_NONE</dt> 
<dd>Protection information is not enabled</dd> 
<dt>NVME_NS_DPS_PI_TYPE1</dt> 
<dd>Protection information is enabled, Type 1</dd> 
<dt>NVME_NS_DPS_PI_TYPE2</dt> 
<dd>Protection information is enabled, Type 2</dd> 
<dt>NVME_NS_DPS_PI_TYPE3</dt> 
<dd>Protection information is enabled, Type 3</dd> 
<dt>NVME_NS_DPS_PI_MASK</dt> 
<dd>Mask to get the value of the PI type</dd> 
<dt>NVME_NS_DPS_PI_FIRST</dt> 
<dd>If set, indicates that the protection information, if enabled, is transferred as the first eight bytes of metadata.</dd>
</dl>
