---
title: "nvme_lm_migration_recv_args(2)"
name: "nvme_lm_migration_recv_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lm_migration_recv_args/"
description: "struct nvme_lm_migration_recv_args – Arguments for the Migration Receive command"
---

<p>struct nvme_lm_migration_recv_args – Arguments for the Migration Receive command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_lm_migration_recv_args {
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
__u8 csuidxp;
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
<dd>Number of Dwords (NUMD): This field specifies the number of dwords to return. This is a 0's based value.</dd> 
<dt>mos</dt> 
<dd>Management Operation Specific (MOS): This field is specific to the SEL type</dd> 
<dt>cntlid</dt> 
<dd>Controller ID: This field specifies the identifier of the controller to which the operation is performed.</dd> 
<dt>csuuidi</dt> 
<dd>Controller State UUID Index (CSUUIDI): A non-zero value in this field specifies the index to a specific entry in the Vendor Specific Controller State UUID Supported. list of the Supported Controller State Formats data structure.</dd> 
<dt>sel</dt> 
<dd>Select (SEL): This field specifies the type of management operation to perform</dd> 
<dt>uidx</dt> 
<dd>UUID Index (UIDX): If this field is set to a non-zero value, then the value of this field is the index of a UUID in the UUID List (refer to Figure 320) that is used by the command.</dd> 
<dt>csuidxp</dt> 
<dd>Controller State UUID Index Parameter (CSUIDXP): This field is vendor specific.</dd>
</dl>
