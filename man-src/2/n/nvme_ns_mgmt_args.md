---
title: "nvme_ns_mgmt_args(2)"
name: "nvme_ns_mgmt_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_mgmt_args/"
description: "struct nvme_ns_mgmt_args – Arguments for NVMe Namespace Management command"
---

<p>struct nvme_ns_mgmt_args – Arguments for NVMe Namespace Management command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_ns_mgmt_args {
__u32 *result;
struct nvme_id_ns *ns;
int args_size;
int fd;
__u32 timeout;
__u32 nsid;
enum nvme_ns_mgmt_sel sel;
__u8 csi;
__u8 rsvd1[3];
void *rsvd2;
struct nvme_ns_mgmt_host_sw_specified *data;
};</code></pre><h2>Members</h2>
<dl> 
<dt>result</dt> 
<dd>NVMe command result</dd> 
<dt>ns</dt> 
<dd>Namespace identification descriptors</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_ns_mgmt_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>nsid</dt> 
<dd>Namespace identifier</dd> 
<dt>sel</dt> 
<dd>Type of management operation to perform</dd> 
<dt>csi</dt> 
<dd>Command Set Identifier</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd> 
<dt>rsvd2</dt> 
<dd>Reserved</dd> 
<dt>data</dt> 
<dd>Host Software Specified Fields</dd>
</dl>
