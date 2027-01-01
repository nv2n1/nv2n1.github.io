---
title: "nvme_eg_event_aggregate_log(2)"
name: "nvme_eg_event_aggregate_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_eg_event_aggregate_log/"
description: "struct nvme_eg_event_aggregate_log – Endurance Group Event Aggregate"
---

<p>struct nvme_eg_event_aggregate_log – Endurance Group Event Aggregate</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_eg_event_aggregate_log {
__le64 nr_entries;
__le16 egids[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>nr_entries</dt> 
<dd>Number of Entries</dd> 
<dt>egids</dt> 
<dd>Endurance Group Identifier</dd>
</dl>
