---
title: "nvmf_connect_data(2)"
name: "nvmf_connect_data"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_connect_data/"
description: "struct nvmf_connect_data – Data payload for the 'connect' command"
---

<p>struct nvmf_connect_data – Data payload for the 'connect' command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvmf_connect_data {
__u8 hostid[16];
__le16 cntlid;
char rsvd4[238];
char subsysnqn[NVME_NQN_LENGTH];
char hostnqn[NVME_NQN_LENGTH];
char rsvd5[256];
};</code></pre><h2>Members</h2>
<dl> 
<dt>hostid</dt> 
<dd>Host ID of the connecting host</dd> 
<dt>cntlid</dt> 
<dd>Requested controller ID</dd> 
<dt>rsvd4</dt> 
<dd>Reserved</dd> 
<dt>subsysnqn</dt> 
<dd>Subsystem NQN to connect to</dd> 
<dt>hostnqn</dt> 
<dd>Host NQN of the connecting host</dd> 
<dt>rsvd5</dt> 
<dd>Reserved</dd>
</dl>
