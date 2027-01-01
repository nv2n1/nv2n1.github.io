---
title: "nvme_id_ns_dpc(2)"
name: "nvme_id_ns_dpc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ns_dpc/"
description: "enum nvme_id_ns_dpc – This field indicates the capabilities for the end-to-end data protection feature."
---

<p>enum nvme_id_ns_dpc – This field indicates the capabilities for the end-to-end data protection feature.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ns_dpc { NVME_NS_DPC_PI_TYPE1 , NVME_NS_DPC_PI_TYPE2 , NVME_NS_DPC_PI_TYPE3 , NVME_NS_DPC_PI_FIRST , NVME_NS_DPC_PI_LAST</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_NS_DPC_PI_TYPE1</dt> 
<dd>If set, indicates that the namespace supports Protection Information Type 1.</dd> 
<dt>NVME_NS_DPC_PI_TYPE2</dt> 
<dd>If set, indicates that the namespace supports Protection Information Type 2.</dd> 
<dt>NVME_NS_DPC_PI_TYPE3</dt> 
<dd>If set, indicates that the namespace supports Protection Information Type 3.</dd> 
<dt>NVME_NS_DPC_PI_FIRST</dt> 
<dd>If set, indicates that the namespace supports protection information transferred as the first eight bytes of metadata.</dd> 
<dt>NVME_NS_DPC_PI_LAST</dt> 
<dd>If set, indicates that the namespace supports protection information transferred as the last eight bytes of metadata.</dd>
</dl>
