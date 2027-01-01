---
title: "nvme_mi_admin_req_hdr(2)"
name: "nvme_mi_admin_req_hdr"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_req_hdr/"
description: "struct nvme_mi_admin_req_hdr – Admin command request header."
---

<p>struct nvme_mi_admin_req_hdr – Admin command request header.</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_admin_req_hdr {
struct nvme_mi_msg_hdr hdr;
__u8 opcode;
__u8 flags;
__le16 ctrl_id;
__le32 cdw1, cdw2, cdw3, cdw4, cdw5;
__le32 doff;
__le32 dlen;
__le32 rsvd0, rsvd1;
__le32 cdw10, cdw11, cdw12, cdw13, cdw14, cdw15;
};</code></pre><h2>Members</h2>
<dl> 
<dt>hdr</dt> 
<dd>Generic MI message header</dd> 
<dt>opcode</dt> 
<dd>Admin command opcode (using enum nvme_admin_opcode)</dd> 
<dt>flags</dt> 
<dd>Command Flags, indicating dlen and doff validity; Only defined in NVMe-MI version 1.1, no fields defined in 1.2 (where the dlen/doff are always considered valid).</dd> 
<dt>ctrl_id</dt> 
<dd>Controller ID target of command</dd> 
<dt>cdw1</dt> 
<dd>Submission Queue Entry doubleword 1</dd> 
<dt>cdw2</dt> 
<dd>Submission Queue Entry doubleword 2</dd> 
<dt>cdw3</dt> 
<dd>Submission Queue Entry doubleword 3</dd> 
<dt>cdw4</dt> 
<dd>Submission Queue Entry doubleword 4</dd> 
<dt>cdw5</dt> 
<dd>Submission Queue Entry doubleword 5</dd> 
<dt>doff</dt> 
<dd>Offset of data to return from command</dd> 
<dt>dlen</dt> 
<dd>Length of sent/returned data</dd> 
<dt>rsvd0</dt> 
<dd>Reserved</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd> 
<dt>cdw10</dt> 
<dd>Submission Queue Entry doubleword 10</dd> 
<dt>cdw11</dt> 
<dd>Submission Queue Entry doubleword 11</dd> 
<dt>cdw12</dt> 
<dd>Submission Queue Entry doubleword 12</dd> 
<dt>cdw13</dt> 
<dd>Submission Queue Entry doubleword 13</dd> 
<dt>cdw14</dt> 
<dd>Submission Queue Entry doubleword 14</dd> 
<dt>cdw15</dt> 
<dd>Submission Queue Entry doubleword 15</dd>
</dl> <h2>Description</h2>
<p>Wire format for Admin command message headers, defined in section 6 of NVMe-MI.</p>
