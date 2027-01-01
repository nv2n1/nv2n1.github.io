---
title: "nvme_get_features_args(2)"
name: "nvme_get_features_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_features_args/"
description: "struct nvme_get_features_args – Arguments for the NVMe Admin Get Feature command"
---

<p>struct nvme_get_features_args – Arguments for the NVMe Admin Get Feature command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_get_features_args {
__u32 *result;
void *data;
int args_size;
int fd;
__u32 timeout;
__u32 nsid;
enum nvme_get_features_sel sel;
__u32 cdw11;
__u32 data_len;
__u8 fid;
__u8 uuidx;
};</code></pre><h2>Members</h2>
<dl> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>data</dt> 
<dd>User address of feature data, if applicable</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_get_features_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>nsid</dt> 
<dd>Namespace ID, if applicable</dd> 
<dt>sel</dt> 
<dd>Select which type of attribute to return, see <i>enum nvme_get_features_sel</i></dd> 
<dt>cdw11</dt> 
<dd>Feature specific command dword11 field</dd> 
<dt>data_len</dt> 
<dd>Length of feature data, if applicable, in bytes</dd> 
<dt>fid</dt> 
<dd>Feature identifier, see <i>enum nvme_features_id</i></dd> 
<dt>uuidx</dt> 
<dd>UUID Index for differentiating vendor specific encoding</dd>
</dl>
