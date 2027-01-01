---
title: "nvme_unit(2)"
name: "nvme_unit"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_unit/"
description: "enum nvme_unit – Defined buffer size and write throughput granularity units"
---

<p>enum nvme_unit – Defined buffer size and write throughput granularity units</p> <h2>SYNOPSIS</h2>
<p>enum nvme_unit { NVME_UNIT_B , NVME_UNIT_1K , NVME_UNIT_1M , NVME_UNIT_1G</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_UNIT_B</dt> 
<dd>Bytes or Bytes/second</dd> 
<dt>NVME_UNIT_1K</dt> 
<dd>1 KiB or 1 KiB/second</dd> 
<dt>NVME_UNIT_1M</dt> 
<dd>1 MiB or 1 MiB/second</dd> 
<dt>NVME_UNIT_1G</dt> 
<dd>1 GiB or 1 GiB/second</dd>
</dl>
