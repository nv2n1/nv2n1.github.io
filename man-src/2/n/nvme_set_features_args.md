---
title: "nvme_set_features_args(2)"
name: "nvme_set_features_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_features_args/"
description: "struct nvme_set_features_args – Arguments for the NVMe Admin Set Feature command"
---

<p>struct nvme_set_features_args – Arguments for the NVMe Admin Set Feature command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_set_features_args {
__u32 *result;
void *data;
int args_size;
int fd;
__u32 timeout;
__u32 nsid;
__u32 cdw11;
__u32 cdw12;
__u32 cdw13;
__u32 cdw15;
__u32 data_len;
bool save;
__u8 uuidx;
__u8 fid;
};</code></pre><h2>Members</h2>
<dl> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>data</dt> 
<dd>User address of feature data, if applicable</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_set_features_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>nsid</dt> 
<dd>Namespace ID, if applicable</dd> 
<dt>cdw11</dt> 
<dd>Value to set the feature to</dd> 
<dt>cdw12</dt> 
<dd>Feature specific command dword12 field</dd> 
<dt>cdw13</dt> 
<dd>Feature specific command dword13 field</dd> 
<dt>cdw15</dt> 
<dd>Feature specific command dword15 field</dd> 
<dt>data_len</dt> 
<dd>Length of feature data, if applicable, in bytes</dd> 
<dt>save</dt> 
<dd>Save value across power states</dd> 
<dt>uuidx</dt> 
<dd>UUID Index for differentiating vendor specific encoding</dd> 
<dt>fid</dt> 
<dd>Feature identifier</dd>
</dl>
