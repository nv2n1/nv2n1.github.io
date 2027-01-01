---
title: "nvme_resv_status(2)"
name: "nvme_resv_status"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_resv_status/"
description: "struct nvme_resv_status – Reservation Status Data Structure"
---

<p>struct nvme_resv_status – Reservation Status Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_resv_status {
__le32 gen;
__u8 rtype;
__u8 regctl[2];
__u8 rsvd7[2];
__u8 ptpls;
__u8 rsvd10[14];
union {
struct {
__u8 rsvd24[40];
struct nvme_registered_ctrl_ext regctl_eds[0];
};
struct nvme_registered_ctrl regctl_ds[0];
};
};</code></pre><h2>Members</h2>
<dl> 
<dt>gen</dt> 
<dd>Generation</dd> 
<dt>rtype</dt> 
<dd>Reservation Type</dd> 
<dt>regctl</dt> 
<dd>Number of Registered Controllers</dd> 
<dt>rsvd7</dt> 
<dd>Reserved</dd> 
<dt>ptpls</dt> 
<dd>Persist Through Power Loss State</dd> 
<dt>rsvd10</dt> 
<dd>Reserved</dd> 
<dt>{unnamed_union}</dt> 
<dd>anonymous</dd> 
<dt>{unnamed_struct}</dt> 
<dd>anonymous</dd> 
<dt>rsvd24</dt> 
<dd>Reserved</dd> 
<dt>regctl_eds</dt> 
<dd>Registered Controller Extended Data Structure</dd> 
<dt>regctl_ds</dt> 
<dd>Registered Controller Data Structure</dd>
</dl>
