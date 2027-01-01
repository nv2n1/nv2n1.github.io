---
title: "nvme_mi_control_req(2)"
name: "nvme_mi_control_req"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_control_req/"
description: "struct nvme_mi_control_req – The Control Primitive request."
---

<p>struct nvme_mi_control_req – The Control Primitive request.</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_control_req {
struct nvme_mi_msg_hdr hdr;
__u8 opcode;
__u8 tag;
__le16 cpsp;
};</code></pre><h2>Members</h2>
<dl> 
<dt>hdr</dt> 
<dd>Generic MI message header</dd> 
<dt>opcode</dt> 
<dd>Control Primitive Opcodes (using <i>enum nvme_mi_control_opcode</i>)</dd> 
<dt>tag</dt> 
<dd>flag - Opaque value passed from request to response</dd> 
<dt>cpsp</dt> 
<dd>Control Primitive Specific Parameter</dd>
</dl>
