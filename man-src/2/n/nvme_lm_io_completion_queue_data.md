---
title: "nvme_lm_io_completion_queue_data(2)"
name: "nvme_lm_io_completion_queue_data"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lm_io_completion_queue_data/"
description: "struct nvme_lm_io_completion_queue_data – I/O Completion Queue data structure. Fields related to the contents of Create I/O Completion Queue command that created an I/O Completion Queue."
---

<p>struct nvme_lm_io_completion_queue_data – I/O Completion Queue data structure. Fields related to the contents of Create I/O Completion Queue command that created an I/O Completion Queue.</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_lm_io_completion_queue_data {
__le64 iocqprp1;
__le16 iocqqsize;
__le16 iocqqid;
__le16 iocqhp;
__le16 iocqtp;
__le32 iocqa;
__u8 rsvd20[4];
};</code></pre><h2>Members</h2>
<dl> 
<dt>iocqprp1</dt> 
<dd>I/O Completion Queue PRP Entry 1 (IOCQPRP1)</dd> 
<dt>iocqqsize</dt> 
<dd>I/O Completion Queue Size (IOCQQSIZE)</dd> 
<dt>iocqqid</dt> 
<dd>I/O Completion Queue Identifier (IOCQQID)</dd> 
<dt>iocqhp</dt> 
<dd>I/O Completion Queue Head Pointer (IOCQHP)</dd> 
<dt>iocqtp</dt> 
<dd>I/O Completion Queue Tail Pointer (IOCQTP)</dd> 
<dt>iocqa</dt> 
<dd>I/O Completion Queue Attributes (IOCQA)</dd> 
<dt>rsvd20</dt> 
<dd>Reserved</dd>
</dl>
