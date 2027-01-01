---
title: "nvme_zns_id_ns(2)"
name: "nvme_zns_id_ns"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_zns_id_ns/"
description: "struct nvme_zns_id_ns – Zoned Namespace Command Set Specific Identify Namespace Data Structure"
---

<p>struct nvme_zns_id_ns – Zoned Namespace Command Set Specific Identify Namespace Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_zns_id_ns {
__le16 zoc;
__le16 ozcs;
__le32 mar;
__le32 mor;
__le32 rrl;
__le32 frl;
__le32 rrl1;
__le32 rrl2;
__le32 rrl3;
__le32 frl1;
__le32 frl2;
__le32 frl3;
__le32 numzrwa;
__le16 zrwafg;
__le16 zrwasz;
__u8 zrwacap;
__u8 rsvd53[2763];
struct nvme_zns_lbafe lbafe[64];
__u8 vs[256];
};</code></pre><h2>Members</h2>
<dl> 
<dt>zoc</dt> 
<dd>Zone Operation Characteristics</dd> 
<dt>ozcs</dt> 
<dd>Optional Zoned Command Support</dd> 
<dt>mar</dt> 
<dd>Maximum Active Resources</dd> 
<dt>mor</dt> 
<dd>Maximum Open Resources</dd> 
<dt>rrl</dt> 
<dd>Reset Recommended Limit</dd> 
<dt>frl</dt> 
<dd>Finish Recommended Limit</dd> 
<dt>rrl1</dt> 
<dd>Reset Recommended Limit 1</dd> 
<dt>rrl2</dt> 
<dd>Reset Recommended Limit 2</dd> 
<dt>rrl3</dt> 
<dd>Reset Recommended Limit 3</dd> 
<dt>frl1</dt> 
<dd>Finish Recommended Limit 1</dd> 
<dt>frl2</dt> 
<dd>Finish Recommended Limit 2</dd> 
<dt>frl3</dt> 
<dd>Finish Recommended Limit 3</dd> 
<dt>numzrwa</dt> 
<dd>Number of ZRWA Resources</dd> 
<dt>zrwafg</dt> 
<dd>ZRWA Flush Granularity</dd> 
<dt>zrwasz</dt> 
<dd>ZRWA Size</dd> 
<dt>zrwacap</dt> 
<dd>ZRWA Capability</dd> 
<dt>rsvd53</dt> 
<dd>Reserved</dd> 
<dt>lbafe</dt> 
<dd>LBA Format Extension</dd> 
<dt>vs</dt> 
<dd>Vendor Specific</dd>
</dl>
