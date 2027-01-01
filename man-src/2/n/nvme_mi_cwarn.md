---
title: "nvme_mi_cwarn(2)"
name: "nvme_mi_cwarn"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_cwarn/"
description: "enum nvme_mi_cwarn – Controller Health Data Structure (CHDS) – Critical Warning (CWARN)"
---

<p>enum nvme_mi_cwarn – Controller Health Data Structure (CHDS) - Critical Warning (CWARN)</p> <h2>SYNOPSIS</h2>
<p>enum nvme_mi_cwarn { NVME_MI_CWARN_ST , NVME_MI_CWARN_TAUT , NVME_MI_CWARN_RD , NVME_MI_CWARN_RO , NVME_MI_CWARN_VMBF</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_MI_CWARN_ST</dt> 
<dd>Spare Threshold</dd> 
<dt>NVME_MI_CWARN_TAUT</dt> 
<dd>Temperature Above or Under Threshold</dd> 
<dt>NVME_MI_CWARN_RD</dt> 
<dd>Reliability Degraded</dd> 
<dt>NVME_MI_CWARN_RO</dt> 
<dd>Read Only</dd> 
<dt>NVME_MI_CWARN_VMBF</dt> 
<dd>Volatile Memory Backup Failed</dd>
</dl>
