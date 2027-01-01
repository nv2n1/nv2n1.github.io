---
title: "nvme_copy_args(2)"
name: "nvme_copy_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_copy_args/"
description: "struct nvme_copy_args – Arguments for the NVMe Copy command"
---

<p>struct nvme_copy_args – Arguments for the NVMe Copy command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_copy_args {
__u64 sdlba;
__u32 *result;
struct nvme_copy_range *copy;
int args_size;
int fd;
__u32 timeout;
__u32 nsid;
__u32 ilbrt;
int lr;
int fua;
__u16 nr;
__u16 dspec;
__u16 lbatm;
__u16 lbat;
__u8 prinfor;
__u8 prinfow;
__u8 dtype;
__u8 format;
__u64 ilbrt_u64;
};</code></pre><h2>Members</h2>
<dl> 
<dt>sdlba</dt> 
<dd>Start destination LBA</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>copy</dt> 
<dd>Range description</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_copy_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of the nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>nsid</dt> 
<dd>Namespace identifier</dd> 
<dt>ilbrt</dt> 
<dd>Initial logical block reference tag</dd> 
<dt>lr</dt> 
<dd>Limited retry</dd> 
<dt>fua</dt> 
<dd>Force unit access</dd> 
<dt>nr</dt> 
<dd>Number of ranges</dd> 
<dt>dspec</dt> 
<dd>Directive specific value</dd> 
<dt>lbatm</dt> 
<dd>Logical block application tag mask</dd> 
<dt>lbat</dt> 
<dd>Logical block application tag</dd> 
<dt>prinfor</dt> 
<dd>Protection information field for read</dd> 
<dt>prinfow</dt> 
<dd>Protection information field for write</dd> 
<dt>dtype</dt> 
<dd>Directive type</dd> 
<dt>format</dt> 
<dd>Descriptor format</dd> 
<dt>ilbrt_u64</dt> 
<dd>Initial logical block reference tag - 8 byte version required for enhanced protection info</dd>
</dl>
