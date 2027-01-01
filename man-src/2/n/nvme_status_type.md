---
title: "nvme_status_type(2)"
name: "nvme_status_type"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_status_type/"
description: "enum nvme_status_type – type encoding for NVMe return values, when represented as an int."
---

<p>enum nvme_status_type – type encoding for NVMe return values, when represented as an int.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_status_type { NVME_STATUS_TYPE_SHIFT , NVME_STATUS_TYPE_MASK , NVME_STATUS_TYPE_NVME , NVME_STATUS_TYPE_MI</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_STATUS_TYPE_SHIFT</dt> 
<dd>shift value for status bits</dd> 
<dt>NVME_STATUS_TYPE_MASK</dt> 
<dd>mask value for status bits</dd> 
<dt>NVME_STATUS_TYPE_NVME</dt> 
<dd>NVMe command status value, typically from CDW3</dd> 
<dt>NVME_STATUS_TYPE_MI</dt> 
<dd>NVMe-MI header status</dd>
</dl> <h2>Description</h2>
<p>The nvme_* api returns an int, with negative values indicating an internal or syscall error, zero signifying success, positive values representing the NVMe status.</p>
<p>That latter case (the NVMe status) may represent status values from different parts of the transport/controller/etc, and are at most 16 bits of data. So, we use the most-significant 3 bits of the signed int to indicate which type of status this is.</p>
