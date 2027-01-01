---
title: "nbft_desc_type(2)"
name: "nbft_desc_type"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nbft_desc_type/"
description: "enum nbft_desc_type – NBFT Elements – Descriptor Types (Figure 5)"
---

<p>enum nbft_desc_type – NBFT Elements - Descriptor Types (Figure 5)</p> <h2>SYNOPSIS</h2>
<p>enum nbft_desc_type { NBFT_DESC_HEADER , NBFT_DESC_CONTROL , NBFT_DESC_HOST , NBFT_DESC_HFI , NBFT_DESC_SSNS , NBFT_DESC_SECURITY , NBFT_DESC_DISCOVERY , NBFT_DESC_HFI_TRINFO , NBFT_DESC_RESERVED_8 , NBFT_DESC_SSNS_EXT_INFO</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NBFT_DESC_HEADER</dt> 
<dd>Header: an ACPI structure header with some additional NBFT specific info.</dd> 
<dt>NBFT_DESC_CONTROL</dt> 
<dd>Control Descriptor: indicates the location of host, HFI, SSNS, security, and discovery descriptors.</dd> 
<dt>NBFT_DESC_HOST</dt> 
<dd>Host Descriptor: host information.</dd> 
<dt>NBFT_DESC_HFI</dt> 
<dd>HFI Descriptor: an indexable table of HFI Descriptors, one for each fabric interface on the host.</dd> 
<dt>NBFT_DESC_SSNS</dt> 
<dd>Subsystem Namespace Descriptor: an indexable table of SSNS Descriptors.</dd> 
<dt>NBFT_DESC_SECURITY</dt> 
<dd>Security Descriptor: an indexable table of Security descriptors.</dd> 
<dt>NBFT_DESC_DISCOVERY</dt> 
<dd>Discovery Descriptor: an indexable table of Discovery Descriptors.</dd> 
<dt>NBFT_DESC_HFI_TRINFO</dt> 
<dd>HFI Transport Descriptor: indicated by an HFI Descriptor, corresponds to a specific transport for a single HFI.</dd> 
<dt>NBFT_DESC_RESERVED_8</dt> 
<dd>Reserved.</dd> 
<dt>NBFT_DESC_SSNS_EXT_INFO</dt> 
<dd>SSNS Extended Info Descriptor: indicated by an SSNS Descriptor if required.</dd>
</dl>
