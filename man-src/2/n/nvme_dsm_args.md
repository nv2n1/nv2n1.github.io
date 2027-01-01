---
title: "nvme_dsm_args(2)"
name: "nvme_dsm_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_dsm_args/"
description: "struct nvme_dsm_args – Arguments for the NVMe Dataset Management command"
---

<p>struct nvme_dsm_args – Arguments for the NVMe Dataset Management command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_dsm_args {
__u32 *result;
struct nvme_dsm_range *dsm;
int args_size;
int fd;
__u32 timeout;
__u32 nsid;
__u32 attrs;
__u16 nr_ranges;
};</code></pre><h2>Members</h2>
<dl> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>dsm</dt> 
<dd>The data set management attributes</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_dsm_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>nsid</dt> 
<dd>Namespace identifier</dd> 
<dt>attrs</dt> 
<dd>DSM attributes, see <i>enum nvme_dsm_attributes</i></dd> 
<dt>nr_ranges</dt> 
<dd>Number of block ranges in the data set management attributes</dd>
</dl>
