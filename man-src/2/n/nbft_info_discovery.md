---
title: "nbft_info_discovery(2)"
name: "nbft_info_discovery"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nbft_info_discovery/"
description: "struct nbft_info_discovery – Discovery Descriptor"
---

<p>struct nbft_info_discovery – Discovery Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nbft_info_discovery {
int index;
struct nbft_info_security *security;
struct nbft_info_hfi *hfi;
char *uri;
char *nqn;
};</code></pre><h2>Members</h2>
<dl> 
<dt>index</dt> 
<dd>The number of this Discovery Descriptor in the Discovery Descriptor List.</dd> 
<dt>security</dt> 
<dd>The Security Profile Descriptor, see <i>struct nbft_info_security</i>.</dd> 
<dt>hfi</dt> 
<dd>The HFI Descriptor associated with this Discovery Descriptor. See <i>struct nbft_info_hfi</i>.</dd> 
<dt>uri</dt> 
<dd>A URI which indicates an NVMe Discovery controller associated with this Discovery Descriptor.</dd> 
<dt>nqn</dt> 
<dd>An NVMe Discovery controller NQN.</dd>
</dl>
