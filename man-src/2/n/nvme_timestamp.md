---
title: "nvme_timestamp(2)"
name: "nvme_timestamp"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_timestamp/"
description: "struct nvme_timestamp – Timestamp – Data Structure for Get Features"
---

<p>struct nvme_timestamp – Timestamp - Data Structure for Get Features</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_timestamp {
__u8 timestamp[6];
__u8 attr;
__u8 rsvd;
};</code></pre><h2>Members</h2>
<dl> 
<dt>timestamp</dt> 
<dd>Timestamp value based on origin and synch field</dd> 
<dt>attr</dt> 
<dd>Attribute</dd> 
<dt>rsvd</dt> 
<dd>Reserved</dd>
</dl>
