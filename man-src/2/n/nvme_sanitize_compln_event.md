---
title: "nvme_sanitize_compln_event(2)"
name: "nvme_sanitize_compln_event"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_sanitize_compln_event/"
description: "struct nvme_sanitize_compln_event – Sanitize Completion Event Data"
---

<p>struct nvme_sanitize_compln_event – Sanitize Completion Event Data</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_sanitize_compln_event {
__le16 sani_prog;
__le16 sani_status;
__le16 cmpln_info;
__u8 rsvd6[2];
};</code></pre><h2>Members</h2>
<dl> 
<dt>sani_prog</dt> 
<dd>Sanitize Progress</dd> 
<dt>sani_status</dt> 
<dd>Sanitize Status</dd> 
<dt>cmpln_info</dt> 
<dd>Completion Information</dd> 
<dt>rsvd6</dt> 
<dd>Reserved</dd>
</dl>
