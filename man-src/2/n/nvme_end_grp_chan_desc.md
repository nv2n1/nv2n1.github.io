---
title: "nvme_end_grp_chan_desc(2)"
name: "nvme_end_grp_chan_desc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_end_grp_chan_desc/"
description: "struct nvme_end_grp_chan_desc – Endurance Group Channel Configuration Descriptor"
---

<p>struct nvme_end_grp_chan_desc – Endurance Group Channel Configuration Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_end_grp_chan_desc {
__le16 egchans;
struct nvme_channel_config_desc chan_config_desc[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>egchans</dt> 
<dd>Number of Channels</dd> 
<dt>chan_config_desc</dt> 
<dd>Channel config descriptors. See <i>struct</i> nvme_channel_config_desc</dd>
</dl>
