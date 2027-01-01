---
title: "nbft_info(2)"
name: "nbft_info"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nbft_info/"
description: "struct nbft_info – The parsed NBFT table data."
---

<p>struct nbft_info – The parsed NBFT table data.</p> <h2>SYNOPSIS</h2>
<pre><code>struct nbft_info {
char *filename;
__u8 *raw_nbft;
ssize_t raw_nbft_size;
struct nbft_info_host host;
struct nbft_info_hfi **hfi_list;
struct nbft_info_security **security_list;
struct nbft_info_discovery **discovery_list;
struct nbft_info_subsystem_ns **subsystem_ns_list;
};</code></pre><h2>Members</h2>
<dl> 
<dt>filename</dt> 
<dd>Path to the NBFT table.</dd> 
<dt>raw_nbft</dt> 
<dd>The original NBFT table contents.</dd> 
<dt>raw_nbft_size</dt> 
<dd>Size of <i>raw_nbft</i>.</dd> 
<dt>host</dt> 
<dd>The Host Descriptor (should match other NBFTs).</dd> 
<dt>hfi_list</dt> 
<dd>The HFI Descriptor List (null-terminated array).</dd> 
<dt>security_list</dt> 
<dd>The Security Profile Descriptor List (null-terminated array).</dd> 
<dt>discovery_list</dt> 
<dd>The Discovery Descriptor List (null-terminated array).</dd> 
<dt>subsystem_ns_list</dt> 
<dd>The SSNS Descriptor List (null-terminated array).</dd>
</dl>
