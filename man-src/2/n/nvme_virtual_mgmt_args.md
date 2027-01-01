---
title: "nvme_virtual_mgmt_args(2)"
name: "nvme_virtual_mgmt_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_virtual_mgmt_args/"
description: "struct nvme_virtual_mgmt_args – Arguments for the NVMe Virtualization resource management command"
---

<p>struct nvme_virtual_mgmt_args – Arguments for the NVMe Virtualization resource management command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_virtual_mgmt_args {
__u32 *result;
int args_size;
int fd;
__u32 timeout;
enum nvme_virt_mgmt_act act;
enum nvme_virt_mgmt_rt rt;
__u16 cntlid;
__u16 nr;
};</code></pre><h2>Members</h2>
<dl> 
<dt>result</dt> 
<dd>If successful, the CQE dword0</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_virtual_mgmt_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>act</dt> 
<dd>Virtual resource action, see <i>enum nvme_virt_mgmt_act</i></dd> 
<dt>rt</dt> 
<dd>Resource type to modify, see <i>enum nvme_virt_mgmt_rt</i></dd> 
<dt>cntlid</dt> 
<dd>Controller id for which resources are bing modified</dd> 
<dt>nr</dt> 
<dd>Number of resources being allocated or assigned</dd>
</dl>
