---
title: "nvmf_adrfam_str(2)"
name: "nvmf_adrfam_str"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_adrfam_str/"
description: "nvmf_adrfam_str – Decode ADRFAM field"
---

<p>nvmf_adrfam_str – Decode ADRFAM field</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvmf_adrfam_str (__u8 adrfam );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>adrfam</dt> 
<dd>value to be decoded</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Decode the address family field in the discovery log page entry.</p> <h2>RETURN</h2>
<p>decoded string</p>
