---
title: "nvme_host_discover_log(2)"
name: "nvme_host_discover_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_host_discover_log/"
description: "struct nvme_host_discover_log – Host Discovery Log"
---

<p>struct nvme_host_discover_log – Host Discovery Log</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_host_discover_log {
__le64 genctr;
__le64 numrec;
__le16 recfmt;
__u8 hdlpf;
__u8 rsvd19;
__le32 thdlpl;
__u8 rsvd24[1000];
struct nvme_host_ext_discover_log hedlpe[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>genctr</dt> 
<dd>Generation Counter</dd> 
<dt>numrec</dt> 
<dd>Number of Records</dd> 
<dt>recfmt</dt> 
<dd>Record Format</dd> 
<dt>hdlpf</dt> 
<dd>Host Discovery Log Page Flags</dd> 
<dt>rsvd19</dt> 
<dd>Reserved</dd> 
<dt>thdlpl</dt> 
<dd>Total Host Discovery Log Page Length</dd> 
<dt>rsvd24</dt> 
<dd>Reserved</dd> 
<dt>hedlpe</dt> 
<dd>Host Extended Discovery Log Page Entry List</dd>
</dl>
