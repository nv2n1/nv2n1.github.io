---
title: "nvme_ctrl_set_unique_discovery_ctrl(2)"
name: "nvme_ctrl_set_unique_discovery_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_set_unique_discovery_ctrl/"
description: "nvme_ctrl_set_unique_discovery_ctrl – Set the 'unique_discovery_ctrl' flag"
---

<p>nvme_ctrl_set_unique_discovery_ctrl – Set the 'unique_discovery_ctrl' flag</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_ctrl_set_unique_discovery_ctrl (nvme_ctrl_t c , bool unique );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller to be modified</dd> 
<dt>unique</dt> 
<dd>value of the unique_disc_ctrl flag</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sets the 'unique_discovery_ctrl' flag in <i>c</i> to specify wheter <i>c</i> is a unique discovery controller</p>
