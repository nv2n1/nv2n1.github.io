---
title: "nbft_info_hfi(2)"
name: "nbft_info_hfi"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nbft_info_hfi/"
description: "struct nbft_info_hfi – Host Fabric Interface (HFI) Descriptor"
---

<p>struct nbft_info_hfi – Host Fabric Interface (HFI) Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nbft_info_hfi {
int index;
char transport[8];
struct nbft_info_hfi_info_tcp tcp_info;
};</code></pre><h2>Members</h2>
<dl> 
<dt>index</dt> 
<dd>HFI Descriptor Index: indicates the number of this HFI Descriptor in the Host Fabric Interface Descriptor List.</dd> 
<dt>transport</dt> 
<dd>Transport Type string (e.g. 'tcp').</dd> 
<dt>tcp_info</dt> 
<dd>The HFI Transport Info Descriptor, see <i>struct nbft_info_hfi_info_tcp</i>.</dd>
</dl>
