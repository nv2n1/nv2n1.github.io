---
title: "nvme_nvm_id_ns(2)"
name: "nvme_nvm_id_ns"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_nvm_id_ns/"
description: "struct nvme_nvm_id_ns – NVME Command Set I/O Command Set Specific Identify Namespace Data Structure"
---

<p>struct nvme_nvm_id_ns – NVME Command Set I/O Command Set Specific Identify Namespace Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_nvm_id_ns {
__le64 lbstm;
__u8 pic;
__u8 pifa;
__u8 rsvd10[2];
__le32 elbaf[64];
__le32 npdgl;
__le32 nprg;
__le32 npra;
__le32 nors;
__le32 npdal;
__le32 lbapss;
__le32 tlbaag;
__u8 rsvd296[3800];
};</code></pre><h2>Members</h2>
<dl> 
<dt>lbstm</dt> 
<dd>Logical Block Storage Tag Mask</dd> 
<dt>pic</dt> 
<dd>Protection Information Capabilities</dd> 
<dt>pifa</dt> 
<dd>Protection Information Format Attribute</dd> 
<dt>rsvd10</dt> 
<dd>Reserved</dd> 
<dt>elbaf</dt> 
<dd>List of Extended LBA Format Support</dd> 
<dt>npdgl</dt> 
<dd>Namespace Preferred Deallocate Granularity Large</dd> 
<dt>nprg</dt> 
<dd>Namespace Preferred Read Granularity</dd> 
<dt>npra</dt> 
<dd>Namespace Preferred Read Alignment</dd> 
<dt>nors</dt> 
<dd>Namespace Optimal Read Size</dd> 
<dt>npdal</dt> 
<dd>Namespace Preferred Deallocate Alignment Large</dd> 
<dt>lbapss</dt> 
<dd>LBA Format Placement Shard Size</dd> 
<dt>tlbaag</dt> 
<dd>Tracked LBA Allocation Granularity</dd> 
<dt>rsvd296</dt> 
<dd>Reserved</dd>
</dl>
