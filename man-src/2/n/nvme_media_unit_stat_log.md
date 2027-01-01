---
title: "nvme_media_unit_stat_log(2)"
name: "nvme_media_unit_stat_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_media_unit_stat_log/"
description: "struct nvme_media_unit_stat_log – Media Unit Status"
---

<p>struct nvme_media_unit_stat_log – Media Unit Status</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_media_unit_stat_log {
__le16 nmu;
__le16 cchans;
__le16 sel_config;
__u8 rsvd6[10];
struct nvme_media_unit_stat_desc mus_desc[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>nmu</dt> 
<dd>Number unit status descriptor</dd> 
<dt>cchans</dt> 
<dd>Number of Channels</dd> 
<dt>sel_config</dt> 
<dd>Selected Configuration</dd> 
<dt>rsvd6</dt> 
<dd>Reserved</dd> 
<dt>mus_desc</dt> 
<dd>Media unit statistic descriptors</dd>
</dl>
