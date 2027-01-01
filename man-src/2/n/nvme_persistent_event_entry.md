---
title: "nvme_persistent_event_entry(2)"
name: "nvme_persistent_event_entry"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_persistent_event_entry/"
description: "struct nvme_persistent_event_entry – Persistent Event"
---

<p>struct nvme_persistent_event_entry – Persistent Event</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_persistent_event_entry {
__u8 etype;
__u8 etype_rev;
__u8 ehl;
__u8 ehai;
__le16 cntlid;
__le64 ets;
__le16 pelpid;
__u8 rsvd16[4];
__le16 vsil;
__le16 el;
};</code></pre><h2>Members</h2>
<dl> 
<dt>etype</dt> 
<dd>Event Type</dd> 
<dt>etype_rev</dt> 
<dd>Event Type Revision</dd> 
<dt>ehl</dt> 
<dd>Event Header Length</dd> 
<dt>ehai</dt> 
<dd>Event Header Additional Info</dd> 
<dt>cntlid</dt> 
<dd>Controller Identifier</dd> 
<dt>ets</dt> 
<dd>Event Timestamp</dd> 
<dt>pelpid</dt> 
<dd>Port Identifier</dd> 
<dt>rsvd16</dt> 
<dd>Reserved</dd> 
<dt>vsil</dt> 
<dd>Vendor Specific Information Length</dd> 
<dt>el</dt> 
<dd>Event Length</dd>
</dl>
