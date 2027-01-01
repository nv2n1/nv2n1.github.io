---
title: "nvme_ns_id_desc_nidt(2)"
name: "nvme_ns_id_desc_nidt"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_id_desc_nidt/"
description: "enum nvme_ns_id_desc_nidt – Known namespace identifier types"
---

<p>enum nvme_ns_id_desc_nidt – Known namespace identifier types</p> <h2>SYNOPSIS</h2>
<p>enum nvme_ns_id_desc_nidt { NVME_NIDT_EUI64 , NVME_NIDT_NGUID , NVME_NIDT_UUID , NVME_NIDT_CSI</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_NIDT_EUI64</dt> 
<dd>IEEE Extended Unique Identifier, the NID field contains a copy of the EUI64 field in the struct nvme_id_ns.eui64.</dd> 
<dt>NVME_NIDT_NGUID</dt> 
<dd>Namespace Globally Unique Identifier, the NID field contains a copy of the NGUID field in struct nvme_id_ns.nguid.</dd> 
<dt>NVME_NIDT_UUID</dt> 
<dd>The NID field contains a 128-bit Universally Unique Identifier (UUID) as specified in RFC 4122.</dd> 
<dt>NVME_NIDT_CSI</dt> 
<dd>The NID field contains the command set identifier.</dd>
</dl>
