---
title: "nvme_pull_model_ddc_req_log(2)"
name: "nvme_pull_model_ddc_req_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_pull_model_ddc_req_log/"
description: "struct nvme_pull_model_ddc_req_log – Pull Model DDC Request Log"
---

<p>struct nvme_pull_model_ddc_req_log – Pull Model DDC Request Log</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_pull_model_ddc_req_log {
__u8 ori;
__u8 rsvd1[3];
__le32 tpdrpl;
__u8 osp[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>ori</dt> 
<dd>Operation Request Identifier</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd> 
<dt>tpdrpl</dt> 
<dd>Total Pull Model DDC Request Log Page Length</dd> 
<dt>osp</dt> 
<dd>Operation Specific Parameters</dd>
</dl>
