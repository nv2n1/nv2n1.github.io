---
title: "nvme_id_endurance_group_list(2)"
name: "nvme_id_endurance_group_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_endurance_group_list/"
description: "struct nvme_id_endurance_group_list – Endurance Group List"
---

<p>struct nvme_id_endurance_group_list – Endurance Group List</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_id_endurance_group_list {
__le16 num;
__le16 identifier[NVME_ID_ENDURANCE_GROUP_LIST_MAX];
};</code></pre><h2>Members</h2>
<dl> 
<dt>num</dt> 
<dd>Number of Identifiers</dd> 
<dt>identifier</dt> 
<dd>Endurance Group Identifier</dd>
</dl>
