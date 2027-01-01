---
title: "nvmf_exat_len(2)"
name: "nvmf_exat_len"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_exat_len/"
description: "nvmf_exat_len – Return length rounded up by 4"
---

<p>nvmf_exat_len – Return length rounded up by 4</p> <h2>SYNOPSIS</h2>
<pre><code>__u16 nvmf_exat_len (size_t val_len );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>val_len</dt> 
<dd>Value length</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Return the size in bytes, rounded to a multiple of 4 (e.g., size of __u32), of the buffer needed to hold the exat value of size <i>val_len</i>.</p> <h2>RETURN</h2>
<p>Length rounded up by 4</p>
