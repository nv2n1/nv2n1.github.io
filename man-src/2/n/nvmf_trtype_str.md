---
title: "nvmf_trtype_str(2)"
name: "nvmf_trtype_str"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_trtype_str/"
description: "nvmf_trtype_str – Decode TRTYPE field"
---

<p>nvmf_trtype_str – Decode TRTYPE field</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvmf_trtype_str (__u8 trtype );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>trtype</dt> 
<dd>value to be decoded</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Decode the transport type field in the discovery log page entry.</p> <h2>RETURN</h2>
<p>decoded string</p>
