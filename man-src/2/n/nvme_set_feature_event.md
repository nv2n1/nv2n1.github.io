---
title: "nvme_set_feature_event(2)"
name: "nvme_set_feature_event"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_feature_event/"
description: "struct nvme_set_feature_event – Set Feature Event Data"
---

<p>struct nvme_set_feature_event – Set Feature Event Data</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_set_feature_event {
__le32 layout;
__le32 cdw_mem[0];
};</code></pre><h2>Members</h2>
<dl> 
<dt>layout</dt> 
<dd>Set Feature Event Layout</dd> 
<dt>cdw_mem</dt> 
<dd>Command Dwords Memory buffer</dd>
</dl>
