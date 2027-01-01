---
title: "nvme_ave_discover_log(2)"
name: "nvme_ave_discover_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ave_discover_log/"
description: "struct nvme_ave_discover_log – AVE Discovery Log"
---

<p>struct nvme_ave_discover_log – AVE Discovery Log</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_ave_discover_log {
__le64 genctr;
__le64 numrec;
__le16 recfmt;
__u8 rsvd18[2];
__le32 tadlpl;
__u8 rsvd24[1000];
struct nvme_ave_discover_log_entry adlpe[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>genctr</dt> 
<dd>Generation Counter</dd> 
<dt>numrec</dt> 
<dd>Number of Records</dd> 
<dt>recfmt</dt> 
<dd>Record Format</dd> 
<dt>rsvd18</dt> 
<dd>Reserved</dd> 
<dt>tadlpl</dt> 
<dd>Total AVE Discovery Log Page Length</dd> 
<dt>rsvd24</dt> 
<dd>Reserved</dd> 
<dt>adlpe</dt> 
<dd>AVE Discovery Log Page Entry List</dd>
</dl>
