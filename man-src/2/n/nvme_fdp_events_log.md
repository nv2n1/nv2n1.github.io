---
title: "nvme_fdp_events_log(2)"
name: "nvme_fdp_events_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fdp_events_log/"
description: "struct nvme_fdp_events_log – FDP Events Log Page"
---

<p>struct nvme_fdp_events_log – FDP Events Log Page</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_fdp_events_log {
__le32 n;
__u8 rsvd4[60];
struct nvme_fdp_event events[63];
};</code></pre><h2>Members</h2>
<dl> 
<dt>n</dt> 
<dd>Number of FDP Events</dd> 
<dt>rsvd4</dt> 
<dd>Reserved</dd> 
<dt>events</dt> 
<dd>FDP Events (<i>struct nvme_fdp_event</i>)</dd>
</dl>
