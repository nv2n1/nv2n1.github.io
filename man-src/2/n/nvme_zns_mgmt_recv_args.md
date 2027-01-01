---
title: "nvme_zns_mgmt_recv_args(2)"
name: "nvme_zns_mgmt_recv_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_zns_mgmt_recv_args/"
description: "struct nvme_zns_mgmt_recv_args – Arguments for the NVMe ZNS Management Receive command"
---

<p>struct nvme_zns_mgmt_recv_args – Arguments for the NVMe ZNS Management Receive command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_zns_mgmt_recv_args {
__u64 slba;
__u32 *result;
void *data;
int args_size;
int fd;
__u32 timeout;
__u32 nsid;
enum nvme_zns_recv_action zra;
__u32 data_len;
__u16 zrasf;
bool zras_feat;
};</code></pre><h2>Members</h2>
<dl> 
<dt>slba</dt> 
<dd>Starting logical block address</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>data</dt> 
<dd>Userspace address of the data</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_zns_mgmt_recv_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>timeout in ms</dd> 
<dt>nsid</dt> 
<dd>Namespace ID</dd> 
<dt>zra</dt> 
<dd>zone receive action</dd> 
<dt>data_len</dt> 
<dd>Length of <i>data</i></dd> 
<dt>zrasf</dt> 
<dd>Zone receive action specific field</dd> 
<dt>zras_feat</dt> 
<dd>Zone receive action specific features</dd>
</dl>
