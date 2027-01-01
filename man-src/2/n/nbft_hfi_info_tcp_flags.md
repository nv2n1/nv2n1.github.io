---
title: "nbft_hfi_info_tcp_flags(2)"
name: "nbft_hfi_info_tcp_flags"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nbft_hfi_info_tcp_flags/"
description: "enum nbft_hfi_info_tcp_flags – HFI Transport Flags"
---

<p>enum nbft_hfi_info_tcp_flags – HFI Transport Flags</p> <h2>SYNOPSIS</h2>
<p>enum nbft_hfi_info_tcp_flags { NBFT_HFI_INFO_TCP_VALID , NBFT_HFI_INFO_TCP_GLOBAL_ROUTE , NBFT_HFI_INFO_TCP_DHCP_OVERRIDE</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NBFT_HFI_INFO_TCP_VALID</dt> 
<dd>Descriptor Valid: if set to 1h, then this descriptor is valid. If cleared to 0h, then this descriptor is reserved.</dd> 
<dt>NBFT_HFI_INFO_TCP_GLOBAL_ROUTE</dt> 
<dd>Global Route vs. Link Local Override Flag: if set to 1h, then the BIOS utilized this interface described by HFI to be the default route with highest priority. If cleared to 0h, then routes are local to their own scope.</dd> 
<dt>NBFT_HFI_INFO_TCP_DHCP_OVERRIDE</dt> 
<dd>DHCP Override: if set to 1, then HFI information was populated by consuming the DHCP on this interface. If cleared to 0h, then the HFI information was set administratively by a configuration interface to the driver and pre-OS envrionment.</dd>
</dl>
