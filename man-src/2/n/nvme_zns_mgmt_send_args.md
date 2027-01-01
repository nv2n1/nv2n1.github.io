---
title: "nvme_zns_mgmt_send_args(2)"
name: "nvme_zns_mgmt_send_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_zns_mgmt_send_args/"
description: "struct nvme_zns_mgmt_send_args – Arguments for the NVMe ZNS Management Send command"
---

<p>struct nvme_zns_mgmt_send_args – Arguments for the NVMe ZNS Management Send command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_zns_mgmt_send_args {
__u64 slba;
__u32 *result;
void *data;
int args_size;
int fd;
__u32 timeout;
__u32 nsid;
enum nvme_zns_send_action zsa;
__u32 data_len;
bool select_all;
__u8 zsaso;
};</code></pre><h2>Members</h2>
<dl> 
<dt>slba</dt> 
<dd>Starting logical block address</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>data</dt> 
<dd>Userspace address of the data</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_zns_mgmt_send_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>timeout in ms</dd> 
<dt>nsid</dt> 
<dd>Namespace ID</dd> 
<dt>zsa</dt> 
<dd>Zone send action</dd> 
<dt>data_len</dt> 
<dd>Length of <i>data</i></dd> 
<dt>select_all</dt> 
<dd>Select all flag</dd> 
<dt>zsaso</dt> 
<dd>Zone Send Action Specific Option</dd>
</dl>
