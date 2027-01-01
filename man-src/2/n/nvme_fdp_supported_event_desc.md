---
title: "nvme_fdp_supported_event_desc(2)"
name: "nvme_fdp_supported_event_desc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fdp_supported_event_desc/"
description: "struct nvme_fdp_supported_event_desc – Supported FDP Event Descriptor"
---

<p>struct nvme_fdp_supported_event_desc – Supported FDP Event Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_fdp_supported_event_desc {
__u8 evt;
__u8 evta;
};</code></pre><h2>Members</h2>
<dl> 
<dt>evt</dt> 
<dd>FDP Event Type</dd> 
<dt>evta</dt> 
<dd>FDP Event Type Attributes (<i>enum nvme_fdp_supported_event_attributes</i>)</dd>
</dl>
