---
title: "nvme_id_directives(2)"
name: "nvme_id_directives"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_directives/"
description: "struct nvme_id_directives – Identify Directive – Return Parameters Data Structure"
---

<p>struct nvme_id_directives – Identify Directive - Return Parameters Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_id_directives {
__u8 supported[32];
__u8 enabled[32];
__u8 rsvd64[4032];
};</code></pre><h2>Members</h2>
<dl> 
<dt>supported</dt> 
<dd>Identify directive is supported</dd> 
<dt>enabled</dt> 
<dd>Identify directive is Enabled</dd> 
<dt>rsvd64</dt> 
<dd>Reserved</dd>
</dl>
