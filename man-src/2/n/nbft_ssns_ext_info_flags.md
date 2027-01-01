---
title: "nbft_ssns_ext_info_flags(2)"
name: "nbft_ssns_ext_info_flags"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nbft_ssns_ext_info_flags/"
description: "enum nbft_ssns_ext_info_flags – Subsystem and Namespace Extended Information Descriptor Flags"
---

<p>enum nbft_ssns_ext_info_flags – Subsystem and Namespace Extended Information Descriptor Flags</p> <h2>SYNOPSIS</h2>
<p>enum nbft_ssns_ext_info_flags { NBFT_SSNS_EXT_INFO_VALID , NBFT_SSNS_EXT_INFO_ADMIN_ASQSZ</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NBFT_SSNS_EXT_INFO_VALID</dt> 
<dd>Descriptor Valid: If set to 1h, then this descriptor is valid. If cleared to 0h, then this descriptor is reserved.</dd> 
<dt>NBFT_SSNS_EXT_INFO_ADMIN_ASQSZ</dt> 
<dd>Administrative ASQSZ: If set to 1h, then the value of the ASQSZ field was provided by administrative configuration for this SSNS record. If cleared to 0h, then the value of the ASQSZ field was either obtained by discovery or assumed by the driver.</dd>
</dl>
