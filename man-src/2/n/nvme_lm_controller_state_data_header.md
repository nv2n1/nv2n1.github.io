---
title: "nvme_lm_controller_state_data_header(2)"
name: "nvme_lm_controller_state_data_header"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lm_controller_state_data_header/"
description: "struct nvme_lm_controller_state_data_header – Controller State data header structure describes the contents of the Controller State data"
---

<p>struct nvme_lm_controller_state_data_header – Controller State data header structure describes the contents of the Controller State data</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_lm_controller_state_data_header {
__le16 ver;
__u8 csattr;
__u8 rsvd3[13];
__u8 nvmecss[16];
__u8 vss[16];
};</code></pre><h2>Members</h2>
<dl> 
<dt>ver</dt> 
<dd>Version of this data structure</dd> 
<dt>csattr</dt> 
<dd>Controller state attributes</dd> 
<dt>rsvd3</dt> 
<dd>Reserved</dd> 
<dt>nvmecss</dt> 
<dd>NVMe Controller state size in dwords</dd> 
<dt>vss</dt> 
<dd>Vendor specific size in dowrds</dd>
</dl>
