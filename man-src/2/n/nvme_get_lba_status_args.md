---
title: "nvme_get_lba_status_args(2)"
name: "nvme_get_lba_status_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_lba_status_args/"
description: "struct nvme_get_lba_status_args – Arguments for the NVMe Get LBA Status command"
---

<p>struct nvme_get_lba_status_args – Arguments for the NVMe Get LBA Status command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_get_lba_status_args {
__u64 slba;
__u32 *result;
struct nvme_lba_status *lbas;
int args_size;
int fd;
__u32 timeout;
__u32 nsid;
__u32 mndw;
enum nvme_lba_status_atype atype;
__u16 rl;
};</code></pre><h2>Members</h2>
<dl> 
<dt>slba</dt> 
<dd>Starting logical block address to check statuses</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>lbas</dt> 
<dd>Data payload to return status descriptors</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_get_lba_status_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>nsid</dt> 
<dd>Namespace ID to retrieve LBA status</dd> 
<dt>mndw</dt> 
<dd>Maximum number of dwords to return</dd> 
<dt>atype</dt> 
<dd>Action type mechanism to determine LBA status descriptors to return, see <i>enum nvme_lba_status_atype</i></dd> 
<dt>rl</dt> 
<dd>Range length from slba to perform the action</dd>
</dl>
