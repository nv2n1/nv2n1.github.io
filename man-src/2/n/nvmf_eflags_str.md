---
title: "nvmf_eflags_str(2)"
name: "nvmf_eflags_str"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_eflags_str/"
description: "nvmf_eflags_str – Decode EFLAGS field"
---

<p>nvmf_eflags_str – Decode EFLAGS field</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvmf_eflags_str (__u16 eflags );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>eflags</dt> 
<dd>value to be decoded</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Decode the EFLAGS field in the discovery log page entry.</p> <h2>RETURN</h2>
<p>decoded string</p>
