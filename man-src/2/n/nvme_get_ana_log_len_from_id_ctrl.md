---
title: "nvme_get_ana_log_len_from_id_ctrl(2)"
name: "nvme_get_ana_log_len_from_id_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_ana_log_len_from_id_ctrl/"
description: "nvme_get_ana_log_len_from_id_ctrl – Retrieve maximum possible ANA log size"
---

<p>nvme_get_ana_log_len_from_id_ctrl – Retrieve maximum possible ANA log size</p> <h2>SYNOPSIS</h2>
<pre><code>size_t nvme_get_ana_log_len_from_id_ctrl (const struct nvme_id_ctrl *id_ctrl , bool rgo );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>id_ctrl</dt> 
<dd>Controller identify data</dd> 
<dt>rgo</dt> 
<dd>If true, return maximum log page size without NSIDs</dd>
</dl> <h2>RETURN</h2>
<p>A byte limit on the size of the controller's ANA log page</p>
