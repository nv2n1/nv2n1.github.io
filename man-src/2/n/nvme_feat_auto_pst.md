---
title: "nvme_feat_auto_pst(2)"
name: "nvme_feat_auto_pst"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_feat_auto_pst/"
description: "struct nvme_feat_auto_pst – Autonomous Power State Transition"
---

<p>struct nvme_feat_auto_pst – Autonomous Power State Transition</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_feat_auto_pst {
__le64 apst_entry[32];
};</code></pre><h2>Members</h2>
<dl> 
<dt>apst_entry</dt> 
<dd>See <i>enum nvme_apst_entry</i></dd>
</dl>
