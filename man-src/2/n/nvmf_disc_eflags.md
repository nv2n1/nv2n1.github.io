---
title: "nvmf_disc_eflags(2)"
name: "nvmf_disc_eflags"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_disc_eflags/"
description: "enum nvmf_disc_eflags – Discovery Log Page entry flags."
---

<p>enum nvmf_disc_eflags – Discovery Log Page entry flags.</p> <h2>SYNOPSIS</h2>
<p>enum nvmf_disc_eflags { NVMF_DISC_EFLAGS_NONE , NVMF_DISC_EFLAGS_DUPRETINFO , NVMF_DISC_EFLAGS_EPCSD , NVMF_DISC_EFLAGS_NCC</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVMF_DISC_EFLAGS_NONE</dt> 
<dd>Indicates that none of the DUPRETINFO or EPCSD features are supported.</dd> 
<dt>NVMF_DISC_EFLAGS_DUPRETINFO</dt> 
<dd>Duplicate Returned Information (DUPRETINFO): Indicates that using the content of this entry to access this Discovery Service returns the same information that is returned by using the content of other entries in this log page that also have this flag set.</dd> 
<dt>NVMF_DISC_EFLAGS_EPCSD</dt> 
<dd>Explicit Persistent Connection Support for Discovery (EPCSD): Indicates that Explicit Persistent Connections are supported for the Discovery controller.</dd> 
<dt>NVMF_DISC_EFLAGS_NCC</dt> 
<dd>No CDC Connectivity (NCC): If set to is currently connected to the CDC. If cleared to '0', then at least one DDC that describes this entry is currently connected to the CDC. If the Discovery controller returning this log page is not a CDC, then this bit shall be cleared to</dd>
</dl>
