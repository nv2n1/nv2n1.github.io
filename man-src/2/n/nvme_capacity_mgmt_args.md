---
title: "nvme_capacity_mgmt_args(2)"
name: "nvme_capacity_mgmt_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_capacity_mgmt_args/"
description: "struct nvme_capacity_mgmt_args – Arguments for the NVMe Capacity Management command"
---

<p>struct nvme_capacity_mgmt_args – Arguments for the NVMe Capacity Management command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_capacity_mgmt_args {
__u32 *result;
int args_size;
int fd;
__u32 timeout;
__u32 cdw11;
__u32 cdw12;
__u16 element_id;
__u8 op;
};</code></pre><h2>Members</h2>
<dl> 
<dt>result</dt> 
<dd>If successful, the CQE dword0 value</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_capacity_mgmt_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>cdw11</dt> 
<dd>Least significant 32 bits of the capacity in bytes of the Endurance Group or NVM Set to be created</dd> 
<dt>cdw12</dt> 
<dd>Most significant 32 bits of the capacity in bytes of the Endurance Group or NVM Set to be created</dd> 
<dt>element_id</dt> 
<dd>Value specific to the value of the Operation field</dd> 
<dt>op</dt> 
<dd>Operation to be performed by the controller</dd>
</dl>
