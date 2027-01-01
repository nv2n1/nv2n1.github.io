---
title: "nvmf_cms_str(2)"
name: "nvmf_cms_str"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_cms_str/"
description: "nvmf_cms_str – Decode RDMA connection management service field"
---

<p>nvmf_cms_str – Decode RDMA connection management service field</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvmf_cms_str (__u8 cms );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>cms</dt> 
<dd>value to be decoded</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Decode the RDMA connection management service field in the discovery log page entry.</p> <h2>RETURN</h2>
<p>decoded string</p>
