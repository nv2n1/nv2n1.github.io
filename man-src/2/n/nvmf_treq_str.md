---
title: "nvmf_treq_str(2)"
name: "nvmf_treq_str"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_treq_str/"
description: "nvmf_treq_str – Decode TREQ field"
---

<p>nvmf_treq_str – Decode TREQ field</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvmf_treq_str (__u8 treq );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>treq</dt> 
<dd>value to be decoded</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Decode the transport requirements field in the discovery log page entry.</p> <h2>RETURN</h2>
<p>decoded string</p>
