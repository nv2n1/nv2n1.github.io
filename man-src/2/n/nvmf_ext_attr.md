---
title: "nvmf_ext_attr(2)"
name: "nvmf_ext_attr"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_ext_attr/"
description: "struct nvmf_ext_attr – Extended Attribute (EXAT)"
---

<p>struct nvmf_ext_attr – Extended Attribute (EXAT)</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvmf_ext_attr {
__le16 exattype;
__le16 exatlen;
__u8 exatval[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>exattype</dt> 
<dd>Extended Attribute Type (EXATTYPE) - see <i>enum</i> nvmf_exattype</dd> 
<dt>exatlen</dt> 
<dd>Extended Attribute Length (EXATLEN)</dd> 
<dt>exatval</dt> 
<dd>Extended Attribute Value (EXATVAL) - size allocated for array must be a multiple of 4 bytes</dd>
</dl>
