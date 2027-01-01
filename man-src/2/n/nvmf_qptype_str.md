---
title: "nvmf_qptype_str(2)"
name: "nvmf_qptype_str"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_qptype_str/"
description: "nvmf_qptype_str – Decode RDMA QP Service type field"
---

<p>nvmf_qptype_str – Decode RDMA QP Service type field</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvmf_qptype_str (__u8 qptype );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>qptype</dt> 
<dd>value to be decoded</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Decode the RDMA QP Service type field in the discovery log page entry.</p> <h2>RETURN</h2>
<p>decoded string</p>
