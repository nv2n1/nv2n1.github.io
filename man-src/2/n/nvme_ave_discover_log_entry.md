---
title: "nvme_ave_discover_log_entry(2)"
name: "nvme_ave_discover_log_entry"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ave_discover_log_entry/"
description: "struct nvme_ave_discover_log_entry – AVE Discovery Log Entry"
---

<p>struct nvme_ave_discover_log_entry – AVE Discovery Log Entry</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_ave_discover_log_entry {
__le32 tel;
char avenqn[224];
__u8 numatr;
__u8 rsvd229[3];
struct nvme_ave_tr_record atr[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>tel</dt> 
<dd>Total Entry Length</dd> 
<dt>avenqn</dt> 
<dd>AVE NQN</dd> 
<dt>numatr</dt> 
<dd>Number of AVE Transport Records</dd> 
<dt>rsvd229</dt> 
<dd>Reserved</dd> 
<dt>atr</dt> 
<dd>AVE Transport Record List</dd>
</dl>
