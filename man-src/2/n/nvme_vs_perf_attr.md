---
title: "nvme_vs_perf_attr(2)"
name: "nvme_vs_perf_attr"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_vs_perf_attr/"
description: "struct nvme_vs_perf_attr – Vendor specific performance attribute structure"
---

<p>struct nvme_vs_perf_attr – Vendor specific performance attribute structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_vs_perf_attr {
__u8 paid[16];
__u8 rsvd16[14];
__le16 attrl;
__u8 vs[4064];
};</code></pre><h2>Members</h2>
<dl> 
<dt>paid</dt> 
<dd>Performance attribute identifier</dd> 
<dt>rsvd16</dt> 
<dd>Reserved</dd> 
<dt>attrl</dt> 
<dd>Attribute Length</dd> 
<dt>vs</dt> 
<dd>Vendor specific</dd>
</dl>
