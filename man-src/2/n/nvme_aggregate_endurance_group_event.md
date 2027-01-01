---
title: "nvme_aggregate_endurance_group_event(2)"
name: "nvme_aggregate_endurance_group_event"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_aggregate_endurance_group_event/"
description: "struct nvme_aggregate_endurance_group_event – Endurance Group Event Aggregate"
---

<p>struct nvme_aggregate_endurance_group_event – Endurance Group Event Aggregate</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_aggregate_endurance_group_event {
__le64 num_entries;
__le16 entries[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>num_entries</dt> 
<dd>Number or entries</dd> 
<dt>entries</dt> 
<dd>List of entries</dd>
</dl>
