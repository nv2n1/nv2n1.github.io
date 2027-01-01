---
title: "nvmf_prtype_str(2)"
name: "nvmf_prtype_str"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_prtype_str/"
description: "nvmf_prtype_str – Decode RDMA Provider type field"
---

<p>nvmf_prtype_str – Decode RDMA Provider type field</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvmf_prtype_str (__u8 prtype );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>prtype</dt> 
<dd>value to be decoded</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Decode the RDMA Provider type field in the discovery log page entry.</p> <h2>RETURN</h2>
<p>decoded string</p>
