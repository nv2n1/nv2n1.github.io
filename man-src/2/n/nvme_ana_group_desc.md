---
title: "nvme_ana_group_desc(2)"
name: "nvme_ana_group_desc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ana_group_desc/"
description: "struct nvme_ana_group_desc – ANA Group Descriptor"
---

<p>struct nvme_ana_group_desc – ANA Group Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_ana_group_desc {
__le32 grpid;
__le32 nnsids;
__le64 chgcnt;
__u8 state;
__u8 rsvd17[15];
__le32 nsids[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>grpid</dt> 
<dd>ANA group id</dd> 
<dt>nnsids</dt> 
<dd>Number of namespaces in <i>nsids</i></dd> 
<dt>chgcnt</dt> 
<dd>Change counter</dd> 
<dt>state</dt> 
<dd>ANA state</dd> 
<dt>rsvd17</dt> 
<dd>Reserved</dd> 
<dt>nsids</dt> 
<dd>List of namespaces</dd>
</dl>
