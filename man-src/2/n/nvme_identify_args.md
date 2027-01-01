---
title: "nvme_identify_args(2)"
name: "nvme_identify_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify_args/"
description: "struct nvme_identify_args – Arguments for the NVMe Identify command"
---

<p>struct nvme_identify_args – Arguments for the NVMe Identify command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_identify_args {
__u32 *result;
void *data;
int args_size;
int fd;
__u32 timeout;
enum nvme_identify_cns cns;
enum nvme_csi csi;
__u32 nsid;
__u16 cntid;
__u16 cns_specific_id;
__u8 uuidx;
};</code></pre><h2>Members</h2>
<dl> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>data</dt> 
<dd>User space destination address to transfer the data</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_identify_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms (0 for default timeout)</dd> 
<dt>cns</dt> 
<dd>The Controller or Namespace structure, see <i>enum</i> nvme_identify_cns</dd> 
<dt>csi</dt> 
<dd>Command Set Identifier</dd> 
<dt>nsid</dt> 
<dd>Namespace identifier, if applicable</dd> 
<dt>cntid</dt> 
<dd>The Controller Identifier, if applicable</dd> 
<dt>cns_specific_id</dt> 
<dd>Identifier that is required for a particular CNS value</dd> 
<dt>uuidx</dt> 
<dd>UUID Index if controller supports this id selection method</dd>
</dl>
