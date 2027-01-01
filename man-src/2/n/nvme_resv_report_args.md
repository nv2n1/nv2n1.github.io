---
title: "nvme_resv_report_args(2)"
name: "nvme_resv_report_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_resv_report_args/"
description: "struct nvme_resv_report_args – Arguments for the NVMe Reservation Report command"
---

<p>struct nvme_resv_report_args – Arguments for the NVMe Reservation Report command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_resv_report_args {
__u32 *result;
struct nvme_resv_status *report;
int args_size;
int fd;
__u32 timeout;
__u32 nsid;
__u32 len;
bool eds;
};</code></pre><h2>Members</h2>
<dl> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>report</dt> 
<dd>The user space destination address to store the reservation report</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_resv_report_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>nsid</dt> 
<dd>Namespace identifier</dd> 
<dt>len</dt> 
<dd>Number of bytes to request transferred with this command</dd> 
<dt>eds</dt> 
<dd>Request extended Data Structure</dd>
</dl>
