---
title: "nvme_dsm_range(2)"
name: "nvme_dsm_range"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_dsm_range/"
description: "struct nvme_dsm_range – Dataset Management – Range Definition"
---

<p>struct nvme_dsm_range – Dataset Management - Range Definition</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_dsm_range {
__le32 cattr;
__le32 nlb;
__le64 slba;
};</code></pre><h2>Members</h2>
<dl> 
<dt>cattr</dt> 
<dd>Context Attributes</dd> 
<dt>nlb</dt> 
<dd>Length in logical blocks</dd> 
<dt>slba</dt> 
<dd>Starting LBA</dd>
</dl>
