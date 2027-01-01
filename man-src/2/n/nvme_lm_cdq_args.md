---
title: "nvme_lm_cdq_args(2)"
name: "nvme_lm_cdq_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lm_cdq_args/"
description: "struct nvme_lm_cdq_args – Arguments for Controller Data Queue (CDQ) command"
---

<p>struct nvme_lm_cdq_args – Arguments for Controller Data Queue (CDQ) command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_lm_cdq_args {
__u32 *result;
void *data;
int args_size;
int fd;
__u32 timeout;
__u16 mos;
__u16 cntlid;
__u16 cdqid;
__u8 sel;
__u8 sz_u8;
__u8 rsvd1[4];
__u32 sz;
};</code></pre><h2>Members</h2>
<dl> 
<dt>result</dt> 
<dd>Set on completion to the command's CQE DWORD 0 controller response</dd> 
<dt>data</dt> 
<dd>Pointer to data</dd> 
<dt>args_size</dt> 
<dd>Length of structure</dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>mos</dt> 
<dd>Management Operation Specific (MOS): This field is specific to the SEL type</dd> 
<dt>cntlid</dt> 
<dd>Controller ID: For Create CDQ, specifies the target migratable controller</dd> 
<dt>cdqid</dt> 
<dd>Controller Data Queue ID (CDQID): For Create CDQ, this field is the CDQID created by the controller if no error is present. For Delete CDQ, this field is the CDQID to delete.</dd> 
<dt>sel</dt> 
<dd>Select (SEL): This field specifies the type of management operation to perform.</dd> 
<dt>sz_u8</dt> 
<dd>For Create CDQ, specifies the size of CDQ, in dwords - 1 byte</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd> 
<dt>sz</dt> 
<dd>For Create CDQ, specifies the size of CDQ, in dwords - 4 byte</dd>
</dl>
