---
title: "nvme_lm_nvme_controller_state_data_header(2)"
name: "nvme_lm_nvme_controller_state_data_header"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lm_nvme_controller_state_data_header/"
description: "struct nvme_lm_nvme_controller_state_data_header – Controller State data structure header"
---

<p>struct nvme_lm_nvme_controller_state_data_header – Controller State data structure header</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_lm_nvme_controller_state_data_header {
__le16 ver;
__le16 niosq;
__le16 niocq;
__le16 rsvd6;
};</code></pre><h2>Members</h2>
<dl> 
<dt>ver</dt> 
<dd>The version of this data structure.</dd> 
<dt>niosq</dt> 
<dd>The number of I/O Submission Queues contained in this data structure.</dd> 
<dt>niocq</dt> 
<dd>The number of I/O Completion Queues contained in this data structure.</dd> 
<dt>rsvd6</dt> 
<dd>Reserved</dd>
</dl>
