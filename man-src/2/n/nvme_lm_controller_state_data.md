---
title: "nvme_lm_controller_state_data(2)"
name: "nvme_lm_controller_state_data"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lm_controller_state_data/"
description: "struct nvme_lm_controller_state_data – Controller State data structure contains data on the controller's state."
---

<p>struct nvme_lm_controller_state_data – Controller State data structure contains data on the controller's state.</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_lm_controller_state_data {
struct nvme_lm_controller_state_data_header hdr;
struct nvme_lm_nvme_controller_state_data data;
};</code></pre><h2>Members</h2>
<dl> 
<dt>hdr</dt> 
<dd>Header</dd> 
<dt>data</dt> 
<dd>Data</dd>
</dl>
