---
title: "nvme_zns_append_args(2)"
name: "nvme_zns_append_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_zns_append_args/"
description: "struct nvme_zns_append_args – Arguments for the NVMe ZNS Append command"
---

<p>struct nvme_zns_append_args – Arguments for the NVMe ZNS Append command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_zns_append_args {
__u64 zslba;
__u64 *result;
void *data;
void *metadata;
int args_size;
int fd;
__u32 timeout;
__u32 nsid;
__u32 ilbrt;
__u32 data_len;
__u32 metadata_len;
__u16 nlb;
__u16 control;
__u16 lbat;
__u16 lbatm;
__u8 rsvd1[4];
__u64 ilbrt_u64;
};</code></pre><h2>Members</h2>
<dl> 
<dt>zslba</dt> 
<dd>Zone start logical block address</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>data</dt> 
<dd>Userspace address of the data</dd> 
<dt>metadata</dt> 
<dd>Userspace address of the metadata</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_zns_append_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>nsid</dt> 
<dd>Namespace ID</dd> 
<dt>ilbrt</dt> 
<dd>Initial logical block reference tag</dd> 
<dt>data_len</dt> 
<dd>Length of <i>data</i></dd> 
<dt>metadata_len</dt> 
<dd>Length of <i>metadata</i></dd> 
<dt>nlb</dt> 
<dd>Number of logical blocks</dd> 
<dt>control</dt> 
 
<dt>lbat</dt> 
<dd>Logical block application tag</dd> 
<dt>lbatm</dt> 
<dd>Logical block application tag mask</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd> 
<dt>ilbrt_u64</dt> 
<dd>Initial logical block reference tag - 8 byte version required for enhanced protection info</dd>
</dl>
