---
title: "nvme_fdp_event_realloc(2)"
name: "nvme_fdp_event_realloc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fdp_event_realloc/"
description: "struct nvme_fdp_event_realloc – Media Reallocated Event Type Specific Information"
---

<p>struct nvme_fdp_event_realloc – Media Reallocated Event Type Specific Information</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_fdp_event_realloc {
__u8 flags;
__u8 rsvd1;
__le16 nlbam;
__le64 lba;
__u8 rsvd12[4];
};</code></pre><h2>Members</h2>
<dl> 
<dt>flags</dt> 
<dd>Event Type Specific flags (<i>enum nvme_fdp_event_realloc_flags</i>)</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd> 
<dt>nlbam</dt> 
<dd>Number of LBAs Moved</dd> 
<dt>lba</dt> 
<dd>Logical Block Address</dd> 
<dt>rsvd12</dt> 
<dd>Reserved</dd>
</dl>
