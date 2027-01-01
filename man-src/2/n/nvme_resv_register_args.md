---
title: "nvme_resv_register_args(2)"
name: "nvme_resv_register_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_resv_register_args/"
description: "struct nvme_resv_register_args – Arguments for the NVMe Reservation Register command"
---

<p>struct nvme_resv_register_args – Arguments for the NVMe Reservation Register command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_resv_register_args {
__u64 crkey;
__u64 nrkey;
__u32 *result;
int args_size;
int fd;
__u32 timeout;
__u32 nsid;
enum nvme_resv_rrega rrega;
enum nvme_resv_cptpl cptpl;
bool iekey;
};</code></pre><h2>Members</h2>
<dl> 
<dt>crkey</dt> 
<dd>The current reservation key associated with the host</dd> 
<dt>nrkey</dt> 
<dd>The new reservation key to be register if action is register or replace</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_resv_register_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>nsid</dt> 
<dd>Namespace identifier</dd> 
<dt>rrega</dt> 
<dd>The registration action, see <i>enum nvme_resv_rrega</i></dd> 
<dt>cptpl</dt> 
<dd>Change persist through power loss, see <i>enum nvme_resv_cptpl</i></dd> 
<dt>iekey</dt> 
<dd>Set to ignore the existing key</dd>
</dl>
