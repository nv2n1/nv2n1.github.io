---
title: "nvme_security_receive_args(2)"
name: "nvme_security_receive_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_security_receive_args/"
description: "struct nvme_security_receive_args – Arguments for the NVMe Security Receive command"
---

<p>struct nvme_security_receive_args – Arguments for the NVMe Security Receive command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_security_receive_args {
__u32 *result;
void *data;
int args_size;
int fd;
__u32 timeout;
__u32 nsid;
__u32 al;
__u32 data_len;
__u8 nssf;
__u8 spsp0;
__u8 spsp1;
__u8 secp;
};</code></pre><h2>Members</h2>
<dl> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>data</dt> 
<dd>Security data payload to send</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_security_receive_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>nsid</dt> 
<dd>Namespace ID to issue security command on</dd> 
<dt>al</dt> 
<dd>Protocol specific allocation length</dd> 
<dt>data_len</dt> 
<dd>Data length of the payload in bytes</dd> 
<dt>nssf</dt> 
<dd>NVMe Security Specific field</dd> 
<dt>spsp0</dt> 
<dd>Security Protocol Specific field</dd> 
<dt>spsp1</dt> 
<dd>Security Protocol Specific field</dd> 
<dt>secp</dt> 
<dd>Security Protocol</dd>
</dl>
