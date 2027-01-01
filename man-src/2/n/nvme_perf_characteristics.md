---
title: "nvme_perf_characteristics(2)"
name: "nvme_perf_characteristics"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_perf_characteristics/"
description: "struct nvme_perf_characteristics – Performance attribute structure"
---

<p>struct nvme_perf_characteristics – Performance attribute structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_perf_characteristics {
union {
struct nvme_std_perf_attr std_perf[0];
struct nvme_perf_attr_id_list id_list[0];
struct nvme_vs_perf_attr vs_perf[0];
__u8 attr_buf[4096];
};
};</code></pre><h2>Members</h2>
<dl> 
<dt>{unnamed_union}</dt> 
<dd>anonymous</dd> 
<dt>std_perf</dt> 
<dd>Standard performance attribute</dd> 
<dt>id_list</dt> 
<dd>Performance attribute identifier list</dd> 
<dt>vs_perf</dt> 
<dd>Vendor specific performance attribute</dd> 
<dt>attr_buf</dt> 
<dd>Attribute buffer</dd>
</dl>
