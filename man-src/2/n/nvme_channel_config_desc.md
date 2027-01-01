---
title: "nvme_channel_config_desc(2)"
name: "nvme_channel_config_desc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_channel_config_desc/"
description: "struct nvme_channel_config_desc – Channel Configuration Descriptor"
---

<p>struct nvme_channel_config_desc – Channel Configuration Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_channel_config_desc {
__le16 chanid;
__le16 chmus;
struct nvme_media_unit_config_desc mu_config_desc[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>chanid</dt> 
<dd>Channel Identifier</dd> 
<dt>chmus</dt> 
<dd>Number Channel Media Units</dd> 
<dt>mu_config_desc</dt> 
<dd>Channel Unit config descriptors. See <i>struct</i> nvme_media_unit_config_desc</dd>
</dl>
