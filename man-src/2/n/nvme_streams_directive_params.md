---
title: "nvme_streams_directive_params(2)"
name: "nvme_streams_directive_params"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_streams_directive_params/"
description: "struct nvme_streams_directive_params – Streams Directive – Return Parameters Data Structure"
---

<p>struct nvme_streams_directive_params – Streams Directive - Return Parameters Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_streams_directive_params {
__le16 msl;
__le16 nssa;
__le16 nsso;
__u8 nssc;
__u8 rsvd[9];
__le32 sws;
__le16 sgs;
__le16 nsa;
__le16 nso;
__u8 rsvd2[6];
};</code></pre><h2>Members</h2>
<dl> 
<dt>msl</dt> 
<dd>Max Streams Limit</dd> 
<dt>nssa</dt> 
<dd>NVM Subsystem Streams Available</dd> 
<dt>nsso</dt> 
<dd>NVM Subsystem Streams Open</dd> 
<dt>nssc</dt> 
<dd>NVM Subsystem Stream Capability</dd> 
<dt>rsvd</dt> 
<dd>Reserved</dd> 
<dt>sws</dt> 
<dd>Stream Write Size</dd> 
<dt>sgs</dt> 
<dd>Stream Granularity Size</dd> 
<dt>nsa</dt> 
<dd>Namespace Streams Allocated</dd> 
<dt>nso</dt> 
<dd>Namespace Streams Open</dd> 
<dt>rsvd2</dt> 
<dd>Reserved</dd>
</dl>
