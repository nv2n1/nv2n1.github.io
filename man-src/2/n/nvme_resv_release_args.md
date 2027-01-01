---
title: "nvme_resv_release_args(2)"
name: "nvme_resv_release_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_resv_release_args/"
description: "struct nvme_resv_release_args – Arguments for the NVMe Reservation Release Command"
---

<p>struct nvme_resv_release_args – Arguments for the NVMe Reservation Release Command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_resv_release_args {
__u64 crkey;
__u32 *result;
int args_size;
int fd;
__u32 timeout;
__u32 nsid;
enum nvme_resv_rtype rtype;
enum nvme_resv_rrela rrela;
bool iekey;
};</code></pre><h2>Members</h2>
<dl> 
<dt>crkey</dt> 
<dd>The current reservation key to release</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_resv_release_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>nsid</dt> 
<dd>Namespace identifier</dd> 
<dt>rtype</dt> 
<dd>The type of reservation to be create, see <i>enum nvme_resv_rtype</i></dd> 
<dt>rrela</dt> 
<dd>Reservation release action, see <i>enum nvme_resv_rrela</i></dd> 
<dt>iekey</dt> 
<dd>Set to ignore the existing key</dd>
</dl>
