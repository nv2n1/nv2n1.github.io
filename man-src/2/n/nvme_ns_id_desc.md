---
title: "nvme_ns_id_desc(2)"
name: "nvme_ns_id_desc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_id_desc/"
description: "struct nvme_ns_id_desc – Namespace identifier type descriptor"
---

<p>struct nvme_ns_id_desc – Namespace identifier type descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_ns_id_desc {
__u8 nidt;
__u8 nidl;
__le16 rsvd;
__u8 nid[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>nidt</dt> 
<dd>Namespace Identifier Type, see <i>enum nvme_ns_id_desc_nidt</i></dd> 
<dt>nidl</dt> 
<dd>Namespace Identifier Length contains the length in bytes of the <i>struct nvme_id_ns</i>.nid.</dd> 
<dt>rsvd</dt> 
<dd>Reserved</dd> 
<dt>nid</dt> 
<dd>Namespace Identifier contains a value that is globally unique and assigned to the namespace when the namespace is created. The length is defined in <i>struct nvme_id_ns</i>.nidl.</dd>
</dl>
