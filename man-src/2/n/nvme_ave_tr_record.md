---
title: "nvme_ave_tr_record(2)"
name: "nvme_ave_tr_record"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ave_tr_record/"
description: "struct nvme_ave_tr_record – AVE Transport Record"
---

<p>struct nvme_ave_tr_record – AVE Transport Record</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_ave_tr_record {
__u8 aveadrfam;
__u8 rsvd1;
__le16 avetrsvcid;
__u8 avetraddr[16];
};</code></pre><h2>Members</h2>
<dl> 
<dt>aveadrfam</dt> 
<dd>AVE Address Family</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd> 
<dt>avetrsvcid</dt> 
<dd>AVE Transport Service Identifier</dd> 
<dt>avetraddr</dt> 
<dd>AVE Transport Address</dd>
</dl>
