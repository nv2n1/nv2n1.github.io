---
title: "nvme_sanitize_nvm_args(2)"
name: "nvme_sanitize_nvm_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_sanitize_nvm_args/"
description: "struct nvme_sanitize_nvm_args – Arguments for the NVMe Sanitize NVM command"
---

<p>struct nvme_sanitize_nvm_args – Arguments for the NVMe Sanitize NVM command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_sanitize_nvm_args {
__u32 *result;
int args_size;
int fd;
__u32 timeout;
enum nvme_sanitize_sanact sanact;
__u32 ovrpat;
bool ause;
__u8 owpass;
bool oipbp;
bool nodas;
bool emvs;
};</code></pre><h2>Members</h2>
<dl> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_sanitize_nvm_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>sanact</dt> 
<dd>Sanitize action, see <i>enum nvme_sanitize_sanact</i></dd> 
<dt>ovrpat</dt> 
<dd>Overwrite pattern</dd> 
<dt>ause</dt> 
<dd>Set to allow unrestricted sanitize exit</dd> 
<dt>owpass</dt> 
<dd>Overwrite pass count</dd> 
<dt>oipbp</dt> 
<dd>Set to overwrite invert pattern between passes</dd> 
<dt>nodas</dt> 
<dd>Set to not deallocate blocks after sanitizing</dd> 
<dt>emvs</dt> 
<dd>Set to enter media verification state</dd>
</dl>
