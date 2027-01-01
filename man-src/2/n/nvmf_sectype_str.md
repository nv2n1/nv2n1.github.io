---
title: "nvmf_sectype_str(2)"
name: "nvmf_sectype_str"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_sectype_str/"
description: "nvmf_sectype_str – Decode SECTYPE field"
---

<p>nvmf_sectype_str – Decode SECTYPE field</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvmf_sectype_str (__u8 sectype );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>sectype</dt> 
<dd>value to be decoded</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Decode the SECTYPE field in the discovery log page entry.</p> <h2>RETURN</h2>
<p>decoded string</p>
