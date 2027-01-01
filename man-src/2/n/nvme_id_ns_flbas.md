---
title: "nvme_id_ns_flbas(2)"
name: "nvme_id_ns_flbas"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ns_flbas/"
description: "enum nvme_id_ns_flbas – This field indicates the LBA data size & metadata size combination that the namespace has been formatted with"
---

<p>enum nvme_id_ns_flbas – This field indicates the LBA data size &amp; metadata size combination that the namespace has been formatted with</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ns_flbas { NVME_NS_FLBAS_LOWER_MASK , NVME_NS_FLBAS_META_EXT , NVME_NS_FLBAS_HIGHER_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_NS_FLBAS_LOWER_MASK</dt> 
<dd>Mask to get the index of one of the supported LBA Formats's least significant 4bits indicated in :c:type:`struct nvme_id_ns &lt;nvme_id_ns&gt;`.lbaf.</dd> 
<dt>NVME_NS_FLBAS_META_EXT</dt> 
<dd>Applicable only if format contains metadata. If this bit is set, indicates that the metadata is transferred at the end of the data LBA, creating an extended data LBA. If cleared, indicates that all of the metadata for a command is transferred as a separate contiguous buffer of data.</dd> 
<dt>NVME_NS_FLBAS_HIGHER_MASK</dt> 
<dd>Mask to get the index of one of the supported LBA Formats's most significant 2bits indicated in :c:type:`struct nvme_id_ns &lt;nvme_id_ns&gt;`.lbaf.</dd>
</dl>
