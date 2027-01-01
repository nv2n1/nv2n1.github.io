---
title: "nvme_mi_read_sc_list(2)"
name: "nvme_mi_read_sc_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_read_sc_list/"
description: "struct nvme_mi_read_sc_list – Management Endpoint Buffer Supported Command List Data Structure"
---

<p>struct nvme_mi_read_sc_list – Management Endpoint Buffer Supported Command List Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_read_sc_list {
__le16 numcmd;
struct nvme_mi_osc cmds[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>numcmd</dt> 
<dd>Number of Commands</dd> 
<dt>cmds</dt> 
<dd>MEB supported Command Data Structure. See <i>struct</i> nvme_mi_osc</dd>
</dl>
