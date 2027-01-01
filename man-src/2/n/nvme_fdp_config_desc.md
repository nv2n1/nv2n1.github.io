---
title: "nvme_fdp_config_desc(2)"
name: "nvme_fdp_config_desc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fdp_config_desc/"
description: "struct nvme_fdp_config_desc – FDP Configuration Descriptor"
---

<p>struct nvme_fdp_config_desc – FDP Configuration Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_fdp_config_desc {
__le16 size;
__u8 fdpa;
__u8 vss;
__le32 nrg;
__le16 nruh;
__le16 maxpids;
__le32 nnss;
__le64 runs;
__le32 erutl;
__u8 rsvd28[36];
struct nvme_fdp_ruh_desc ruhs[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>size</dt> 
<dd>Descriptor size</dd> 
<dt>fdpa</dt> 
<dd>FDP Attributes (<i>enum nvme_fdp_config_fdpa</i>)</dd> 
<dt>vss</dt> 
<dd>Vendor Specific Size</dd> 
<dt>nrg</dt> 
<dd>Number of Reclaim Groups</dd> 
<dt>nruh</dt> 
<dd>Number of Reclaim Unit Handles</dd> 
<dt>maxpids</dt> 
<dd>Max Placement Identifiers</dd> 
<dt>nnss</dt> 
<dd>Number of Namespaces Supported</dd> 
<dt>runs</dt> 
<dd>Reclaim Unit Nominal Size</dd> 
<dt>erutl</dt> 
<dd>Estimated Reclaim Unit Time Limit</dd> 
<dt>rsvd28</dt> 
<dd>Reserved</dd> 
<dt>ruhs</dt> 
<dd>Reclaim Unit Handle descriptors (<i>struct nvme_fdp_ruh_desc</i>)</dd>
</dl>
