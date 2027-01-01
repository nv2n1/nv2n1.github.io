---
title: "nvme_get_log_args(2)"
name: "nvme_get_log_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_log_args/"
description: "struct nvme_get_log_args – Arguments for the NVMe Admin Get Log command"
---

<p>struct nvme_get_log_args – Arguments for the NVMe Admin Get Log command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_get_log_args {
__u64 lpo;
__u32 *result;
void *log;
int args_size;
int fd;
__u32 timeout;
enum nvme_cmd_get_log_lid lid;
__u32 len;
__u32 nsid;
enum nvme_csi csi;
__u16 lsi;
__u8 lsp;
__u8 uuidx;
bool rae;
bool ot;
};</code></pre><h2>Members</h2>
<dl> 
<dt>lpo</dt> 
<dd>Log page offset for partial log transfers</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>log</dt> 
<dd>User space destination address to transfer the data</dd> 
<dt>args_size</dt> 
<dd>Length of the structure</dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>lid</dt> 
<dd>Log page identifier, see <i>enum nvme_cmd_get_log_lid</i> for known values</dd> 
<dt>len</dt> 
<dd>Length of provided user buffer to hold the log data in bytes</dd> 
<dt>nsid</dt> 
<dd>Namespace identifier, if applicable</dd> 
<dt>csi</dt> 
<dd>Command set identifier, see <i>enum nvme_csi</i> for known values</dd> 
<dt>lsi</dt> 
<dd>Log Specific Identifier</dd> 
<dt>lsp</dt> 
<dd>Log specific field</dd> 
<dt>uuidx</dt> 
<dd>UUID selection, if supported</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>ot</dt> 
<dd>Offset Type; if set <i>lpo</i> specifies the index into the list of data structures, otherwise <i>lpo</i> specifies the byte offset into the log page.</dd>
</dl>
