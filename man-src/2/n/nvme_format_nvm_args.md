---
title: "nvme_format_nvm_args(2)"
name: "nvme_format_nvm_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_format_nvm_args/"
description: "struct nvme_format_nvm_args – Arguments for the Format Nvme Namespace command"
---

<p>struct nvme_format_nvm_args – Arguments for the Format Nvme Namespace command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_format_nvm_args {
__u32 *result;
int args_size;
int fd;
__u32 timeout;
__u32 nsid;
enum nvme_cmd_format_mset mset;
enum nvme_cmd_format_pi pi;
enum nvme_cmd_format_pil pil;
enum nvme_cmd_format_ses ses;
__u8 lbaf;
__u8 rsvd1[7];
__u8 lbafu;
};</code></pre><h2>Members</h2>
<dl> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_format_nvm_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Set to override default timeout to this value in milliseconds; useful for long running formats. 0 will use system default.</dd> 
<dt>nsid</dt> 
<dd>Namespace ID to format</dd> 
<dt>mset</dt> 
<dd>Metadata settings (extended or separated), true if extended</dd> 
<dt>pi</dt> 
<dd>Protection information type</dd> 
<dt>pil</dt> 
<dd>Protection information location (beginning or end), true if end</dd> 
<dt>ses</dt> 
<dd>Secure erase settings</dd> 
<dt>lbaf</dt> 
<dd>Logical block address format least significant 4 bits</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd> 
<dt>lbafu</dt> 
<dd>Logical block address format most significant 2 bits</dd>
</dl>
