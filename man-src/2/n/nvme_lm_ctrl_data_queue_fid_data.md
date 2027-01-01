---
title: "nvme_lm_ctrl_data_queue_fid_data(2)"
name: "nvme_lm_ctrl_data_queue_fid_data"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lm_ctrl_data_queue_fid_data/"
description: "struct nvme_lm_ctrl_data_queue_fid_data – Get Controller Data Queue feature data"
---

<p>struct nvme_lm_ctrl_data_queue_fid_data – Get Controller Data Queue feature data</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_lm_ctrl_data_queue_fid_data {
__le32 hp;
__le32 tpt;
};</code></pre><h2>Members</h2>
<dl> 
<dt>hp</dt> 
<dd>Head Pointer</dd> 
<dt>tpt</dt> 
<dd>Tail Pointer Trigger</dd>
</dl>
