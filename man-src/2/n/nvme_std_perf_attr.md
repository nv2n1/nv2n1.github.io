---
title: "nvme_std_perf_attr(2)"
name: "nvme_std_perf_attr"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_std_perf_attr/"
description: "struct nvme_std_perf_attr – Standard performance attribute structure"
---

<p>struct nvme_std_perf_attr – Standard performance attribute structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_std_perf_attr {
__u8 rsvd0[4];
__u8 r4karl;
__u8 rsvd5[4091];
};</code></pre><h2>Members</h2>
<dl> 
<dt>rsvd0</dt> 
<dd>Reserved</dd> 
<dt>r4karl</dt> 
<dd>Random 4 KiB average read latency</dd> 
<dt>rsvd5</dt> 
<dd>Reserved</dd>
</dl>
