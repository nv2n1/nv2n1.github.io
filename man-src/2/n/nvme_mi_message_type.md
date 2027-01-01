---
title: "nvme_mi_message_type(2)"
name: "nvme_mi_message_type"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_message_type/"
description: "enum nvme_mi_message_type – NVMe-MI message type field."
---

<p>enum nvme_mi_message_type – NVMe-MI message type field.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_mi_message_type { NVME_MI_MT_CONTROL , NVME_MI_MT_MI , NVME_MI_MT_ADMIN , NVME_MI_MT_PCIE , NVME_MI_MT_AE</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_MI_MT_CONTROL</dt> 
<dd>NVME-MI Control Primitive</dd> 
<dt>NVME_MI_MT_MI</dt> 
<dd>NVMe-MI command</dd> 
<dt>NVME_MI_MT_ADMIN</dt> 
<dd>NVMe Admin command</dd> 
<dt>NVME_MI_MT_PCIE</dt> 
<dd>PCIe command</dd> 
<dt>NVME_MI_MT_AE</dt> 
<dd>Asynchronous Event</dd>
</dl> <h2>Description</h2>
<p>Used as byte 1 of both request and response messages (NMIMT bits of NMP byte). Not to be confused with the MCTP message type in byte 0.</p>
