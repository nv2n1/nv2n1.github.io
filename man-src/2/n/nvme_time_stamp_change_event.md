---
title: "nvme_time_stamp_change_event(2)"
name: "nvme_time_stamp_change_event"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_time_stamp_change_event/"
description: "struct nvme_time_stamp_change_event – Timestamp Change Event"
---

<p>struct nvme_time_stamp_change_event – Timestamp Change Event</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_time_stamp_change_event {
__le64 previous_timestamp;
__le64 ml_secs_since_reset;
};</code></pre><h2>Members</h2>
<dl> 
<dt>previous_timestamp</dt> 
<dd>Previous Timestamp</dd> 
<dt>ml_secs_since_reset</dt> 
<dd>Milliseconds Since Reset</dd>
</dl>
