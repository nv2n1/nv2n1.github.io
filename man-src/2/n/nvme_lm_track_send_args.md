---
title: "nvme_lm_track_send_args(2)"
name: "nvme_lm_track_send_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lm_track_send_args/"
description: "struct nvme_lm_track_send_args – Arguments for the Track Send command"
---

<p>struct nvme_lm_track_send_args – Arguments for the Track Send command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_lm_track_send_args {
__u32 *result;
int args_size;
int fd;
__u32 timeout;
__u16 mos;
__u16 cdqid;
__u8 sel;
};</code></pre><h2>Members</h2>
<dl> 
<dt>result</dt> 
<dd>Set on completion to the command's CQE DWORD 0 controller response</dd> 
<dt>args_size</dt> 
<dd>Length of structure</dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>mos</dt> 
<dd>Management Operation Specific (MOS): This field is specific to the SEL type</dd> 
<dt>cdqid</dt> 
<dd>Controller Data Queue ID (CDQID)</dd> 
<dt>sel</dt> 
<dd>Select (SEL): This field specifies the type of management operation to perform</dd>
</dl>
