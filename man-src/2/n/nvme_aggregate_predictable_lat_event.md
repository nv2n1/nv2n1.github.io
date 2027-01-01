---
title: "nvme_aggregate_predictable_lat_event(2)"
name: "nvme_aggregate_predictable_lat_event"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_aggregate_predictable_lat_event/"
description: "struct nvme_aggregate_predictable_lat_event – Predictable Latency Event Aggregate Log Page"
---

<p>struct nvme_aggregate_predictable_lat_event – Predictable Latency Event Aggregate Log Page</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_aggregate_predictable_lat_event {
__le64 num_entries;
__le16 entries[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>num_entries</dt> 
<dd>Number of entries</dd> 
<dt>entries</dt> 
<dd>Entry list</dd>
</dl>
