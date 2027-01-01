---
title: "nvme_passthru_cmd64(2)"
name: "nvme_passthru_cmd64"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_passthru_cmd64/"
description: "struct nvme_passthru_cmd64 – 64-bit nvme passthrough command structure"
---

<p>struct nvme_passthru_cmd64 – 64-bit nvme passthrough command structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_passthru_cmd64 {
__u8 opcode;
__u8 flags;
__u16 rsvd1;
__u32 nsid;
__u32 cdw2;
__u32 cdw3;
__u64 metadata;
__u64 addr;
__u32 metadata_len;
__u32 data_len;
__u32 cdw10;
__u32 cdw11;
__u32 cdw12;
__u32 cdw13;
__u32 cdw14;
__u32 cdw15;
__u32 timeout_ms;
__u32 rsvd2;
__u64 result;
};</code></pre><h2>Members</h2>
<dl> 
<dt>opcode</dt> 
<dd>Operation code, see <i>enum nvme_io_opcodes</i> and <i>enum nvme_admin_opcodes</i></dd> 
<dt>flags</dt> 
<dd>Not supported: intended for command flags (eg: SGL, FUSE)</dd> 
<dt>rsvd1</dt> 
<dd>Reserved for future use</dd> 
<dt>nsid</dt> 
<dd>Namespace Identifier, or Fabrics type</dd> 
<dt>cdw2</dt> 
<dd>Command Dword 2 (no spec defined use)</dd> 
<dt>cdw3</dt> 
<dd>Command Dword 3 (no spec defined use)</dd> 
<dt>metadata</dt> 
<dd>User space address to metadata buffer (NULL if not used)</dd> 
<dt>addr</dt> 
<dd>User space address to data buffer (NULL if not used)</dd> 
<dt>metadata_len</dt> 
<dd>Metadata buffer transfer length</dd> 
<dt>data_len</dt> 
<dd>Data buffer transfer length</dd> 
<dt>cdw10</dt> 
<dd>Command Dword 10 (command specific)</dd> 
<dt>cdw11</dt> 
<dd>Command Dword 11 (command specific)</dd> 
<dt>cdw12</dt> 
<dd>Command Dword 12 (command specific)</dd> 
<dt>cdw13</dt> 
<dd>Command Dword 13 (command specific)</dd> 
<dt>cdw14</dt> 
<dd>Command Dword 14 (command specific)</dd> 
<dt>cdw15</dt> 
<dd>Command Dword 15 (command specific)</dd> 
<dt>timeout_ms</dt> 
<dd>If non-zero, overrides system default timeout in milliseconds</dd> 
<dt>rsvd2</dt> 
<dd>Reserved for future use (and fills an implicit struct pad</dd> 
<dt>result</dt> 
<dd>Set on completion to the command's CQE DWORD 0-1 controller response</dd>
</dl>
