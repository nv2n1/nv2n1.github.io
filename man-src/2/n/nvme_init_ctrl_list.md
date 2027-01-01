---
title: "nvme_init_ctrl_list(2)"
name: "nvme_init_ctrl_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_init_ctrl_list/"
description: "nvme_init_ctrl_list – Initialize an nvme_ctrl_list structure from an array."
---

<p>nvme_init_ctrl_list – Initialize an nvme_ctrl_list structure from an array.</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_init_ctrl_list (struct nvme_ctrl_list *cntlist , __u16 num_ctrls , __u16 *ctrlist );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>cntlist</dt> 
<dd>The controller list structure to initialize</dd> 
<dt>num_ctrls</dt> 
<dd>The number of controllers in the array, <i>ctrlist</i>.</dd> 
<dt>ctrlist</dt> 
<dd>An array of controller identifiers in CPU native endian.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This is intended to be used with any command that takes a controller list argument. See <b>nvme_ns_attach_ctrls</b> and <b>nvme_ns_detach</b>.</p>
