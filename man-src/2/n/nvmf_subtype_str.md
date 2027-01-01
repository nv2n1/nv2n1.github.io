---
title: "nvmf_subtype_str(2)"
name: "nvmf_subtype_str"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_subtype_str/"
description: "nvmf_subtype_str – Decode SUBTYPE field"
---

<p>nvmf_subtype_str – Decode SUBTYPE field</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvmf_subtype_str (__u8 subtype );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>subtype</dt> 
<dd>value to be decoded</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Decode the subsystem type field in the discovery log page entry.</p> <h2>RETURN</h2>
<p>decoded string</p>
