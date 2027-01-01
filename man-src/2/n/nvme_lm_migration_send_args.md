---
title: "nvme_lm_migration_send_args(2)"
name: "nvme_lm_migration_send_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lm_migration_send_args/"
description: "struct nvme_lm_migration_send_args – Arguments for the Migration Send command"
---

<p>struct nvme_lm_migration_send_args – Arguments for the Migration Send command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_lm_migration_send_args {
__u64 offset;
__u32 *result;
void *data;
int args_size;
int fd;
__u32 timeout;
__u32 numd;
__u16 mos;
__u16 cntlid;
__u16 csuuidi;
__u8 sel;
__u8 uidx;
__u8 stype;
__u8 seqind;
__u8 csvi;
bool dudmq;
};</code></pre><h2>Members</h2>
<dl> 
<dt>offset</dt> 
<dd>Offset: This field specifies the offset, in bytes, within the data available to be returned and specifies the starting point for that data for what is actually returned to the host.</dd> 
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
<dt>numd</dt> 
<dd>Number of Dwords (NUMD): This field specifies the number of dwords being transferred</dd> 
<dt>mos</dt> 
<dd>Management Operation Specific (MOS): This field is specific to the SEL type</dd> 
<dt>cntlid</dt> 
<dd>Controller ID: This field specifies the identifier of the controller to which the operation is performed.</dd> 
<dt>csuuidi</dt> 
<dd>Controller State UUID Index (CSUUIDI): A non-zero value in this field specifies the index to a specific entry in the Vendor Specific Controller State UUID Supported. list of the Supported Controller State Formats data structure.</dd> 
<dt>sel</dt> 
<dd>Select (SEL): This field specifies the type of management operation to perform.</dd> 
<dt>uidx</dt> 
<dd>UUID Index (UIDX): If this field is set to a non-zero value, then the value of this field is the index of a UUID in the UUID List (refer to Figure 320) that is used by the command.</dd> 
<dt>stype</dt> 
<dd>Suspend Type (STYPE): This field specifies the type of suspend.</dd> 
<dt>seqind</dt> 
<dd>Sequence Identifier (SEQIND): This field identified the sequences of this Migration Send command in relation to other Migration Send commands.</dd> 
<dt>csvi</dt> 
<dd>Controller State Version Index (CSVI): A non-zero value in this field specifies the index to a specific entry in the NVMe Controller State Version list of the Supported Controller State Formats data structure.</dd> 
<dt>dudmq</dt> 
<dd>Delete User Data Migration Queue (DUDMQ): If set, the migration queue is deleted is deleted as part of the Suspend operation. If cleared, it is retained.</dd>
</dl>
