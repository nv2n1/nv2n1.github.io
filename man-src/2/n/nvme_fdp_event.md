---
title: "nvme_fdp_event(2)"
name: "nvme_fdp_event"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fdp_event/"
description: "struct nvme_fdp_event – FDP Event"
---

<p>struct nvme_fdp_event – FDP Event</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_fdp_event {
__u8 type;
__u8 flags;
__le16 pid;
struct nvme_timestamp ts;
__le32 nsid;
__u8 type_specific[16];
__le16 rgid;
__u8 ruhid;
__u8 rsvd35[5];
__u8 vs[24];
};</code></pre><h2>Members</h2>
<dl> 
<dt>type</dt> 
<dd>Event Type (<i>enum nvme_fdp_event_type</i>)</dd> 
<dt>flags</dt> 
<dd>Event Flags (<i>enum nvme_fdp_event_flags</i>)</dd> 
<dt>pid</dt> 
<dd>Placement Identifier</dd> 
<dt>ts</dt> 
<dd>Timestamp</dd> 
<dt>nsid</dt> 
<dd>Namespace Identifier</dd> 
<dt>type_specific</dt> 
<dd>Event Type Specific Information</dd> 
<dt>rgid</dt> 
<dd>Reclaim Group Identifier</dd> 
<dt>ruhid</dt> 
<dd>Reclaim Unit Handle Identifier</dd> 
<dt>rsvd35</dt> 
<dd>Reserved</dd> 
<dt>vs</dt> 
<dd>Vendor Specific</dd>
</dl>
