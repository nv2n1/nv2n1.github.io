---
title: "nvme_feat_host_behavior(2)"
name: "nvme_feat_host_behavior"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_feat_host_behavior/"
description: "struct nvme_feat_host_behavior – Host Behavior Support – Data Structure"
---

<p>struct nvme_feat_host_behavior – Host Behavior Support - Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_feat_host_behavior {
__u8 acre;
__u8 etdas;
__u8 lbafee;
__u8 hdisns;
__le16 cdfe;
__u8 rsvd6[506];
};</code></pre><h2>Members</h2>
<dl> 
<dt>acre</dt> 
<dd>Advanced Command Retry Enable</dd> 
<dt>etdas</dt> 
<dd>Extended Telemetry Data Area 4 Supported</dd> 
<dt>lbafee</dt> 
<dd>LBA Format Extension Enable</dd> 
<dt>hdisns</dt> 
<dd>Host Dispersed Namespace Support</dd> 
<dt>cdfe</dt> 
<dd>Copy Descriptor Formats Enable</dd> 
<dt>rsvd6</dt> 
<dd>Reserved</dd>
</dl>
