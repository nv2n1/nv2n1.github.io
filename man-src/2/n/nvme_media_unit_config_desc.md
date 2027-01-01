---
title: "nvme_media_unit_config_desc(2)"
name: "nvme_media_unit_config_desc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_media_unit_config_desc/"
description: "struct nvme_media_unit_config_desc – Media Unit Configuration Descriptor"
---

<p>struct nvme_media_unit_config_desc – Media Unit Configuration Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_media_unit_config_desc {
__le16 muid;
__u8 rsvd2[4];
__le16 mudl;
};</code></pre><h2>Members</h2>
<dl> 
<dt>muid</dt> 
<dd>Media Unit Identifier</dd> 
<dt>rsvd2</dt> 
<dd>Reserved</dd> 
<dt>mudl</dt> 
<dd>Media Unit Descriptor Length</dd>
</dl>
