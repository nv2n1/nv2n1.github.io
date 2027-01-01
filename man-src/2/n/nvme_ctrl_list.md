---
title: "nvme_ctrl_list(2)"
name: "nvme_ctrl_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_list/"
description: "struct nvme_ctrl_list – Controller List"
---

<p>struct nvme_ctrl_list – Controller List</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_ctrl_list {
__le16 num;
__le16 identifier[NVME_ID_CTRL_LIST_MAX];
};</code></pre><h2>Members</h2>
<dl> 
<dt>num</dt> 
<dd>Number of Identifiers</dd> 
<dt>identifier</dt> 
<dd>NVM subsystem unique controller identifier</dd>
</dl>
