---
title: "nvme_psd_flags(2)"
name: "nvme_psd_flags"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_psd_flags/"
description: "enum nvme_psd_flags – Possible flag values in nvme power state descriptor"
---

<p>enum nvme_psd_flags – Possible flag values in nvme power state descriptor</p> <h2>SYNOPSIS</h2>
<p>enum nvme_psd_flags { NVME_PSD_FLAGS_MXPS , NVME_PSD_FLAGS_NOPS</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_PSD_FLAGS_MXPS</dt> 
<dd>Indicates the scale for the Maximum Power field. If this bit is cleared, then the scale of the Maximum Power field is in 0.01 Watts. If this bit is set, then the scale of the Maximum Power field is in 0.0001 Watts.</dd> 
<dt>NVME_PSD_FLAGS_NOPS</dt> 
<dd>Indicates whether the controller processes I/O commands in this power state. If this bit is cleared, then the controller processes I/O commands in this power state. If this bit is set, then the controller does not process I/O commands in this power state.</dd>
</dl>
