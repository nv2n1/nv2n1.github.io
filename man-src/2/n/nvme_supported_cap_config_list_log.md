---
title: "nvme_supported_cap_config_list_log(2)"
name: "nvme_supported_cap_config_list_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_supported_cap_config_list_log/"
description: "struct nvme_supported_cap_config_list_log – Supported Capacity Configuration list log page"
---

<p>struct nvme_supported_cap_config_list_log – Supported Capacity Configuration list log page</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_supported_cap_config_list_log {
__u8 sccn;
__u8 rsvd1[15];
struct nvme_capacity_config_desc cap_config_desc[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>sccn</dt> 
<dd>Number of capacity configuration</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd> 
<dt>cap_config_desc</dt> 
<dd>Capacity configuration descriptor. See <i>struct</i> nvme_capacity_config_desc</dd>
</dl>
