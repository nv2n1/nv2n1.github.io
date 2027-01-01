---
title: "nvme_perf_attr_id_list(2)"
name: "nvme_perf_attr_id_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_perf_attr_id_list/"
description: "struct nvme_perf_attr_id_list – Performance attribute identifier list structure"
---

<p>struct nvme_perf_attr_id_list – Performance attribute identifier list structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_perf_attr_id_list {
__u8 attrtyp;
__u8 msvspa;
__u8 usvspa;
__u8 rsvd3[13];
struct nvme_perf_attr_id id_list[63];
__u8 rsvd1024[3072];
};</code></pre><h2>Members</h2>
<dl> 
<dt>attrtyp</dt> 
<dd>Bits 7-3: Reserved Bits 2-0: Attribute type</dd> 
<dt>msvspa</dt> 
<dd>Maximum saveable vendor specific performance attributes</dd> 
<dt>usvspa</dt> 
<dd>Unused saveable vendor specific performance attributes</dd> 
<dt>rsvd3</dt> 
<dd>Reserved</dd> 
<dt>id_list</dt> 
<dd>Performance attribute identifier list</dd> 
<dt>rsvd1024</dt> 
<dd>Reserved</dd>
</dl>
