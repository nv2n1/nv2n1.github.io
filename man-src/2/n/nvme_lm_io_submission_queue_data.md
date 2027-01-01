---
title: "nvme_lm_io_submission_queue_data(2)"
name: "nvme_lm_io_submission_queue_data"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lm_io_submission_queue_data/"
description: "struct nvme_lm_io_submission_queue_data – I/O Submission Queue data structure. Fields related to the contents of Create I/O Submission Queue command that created an I/O Submission Queue."
---

<p>struct nvme_lm_io_submission_queue_data – I/O Submission Queue data structure. Fields related to the contents of Create I/O Submission Queue command that created an I/O Submission Queue.</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_lm_io_submission_queue_data {
__le64 iosqprp1;
__le16 iosqqsize;
__le16 iosqqid;
__le16 iosqcqid;
__le16 iosqa;
__le16 iosqhp;
__le16 iosqtp;
__u8 rsvd20[4];
};</code></pre><h2>Members</h2>
<dl> 
<dt>iosqprp1</dt> 
<dd>I/O Submission PRP Entry 1 (IOSQPRP1)</dd> 
<dt>iosqqsize</dt> 
<dd>I/O Submission Queue Size (IOSQQSIZE)</dd> 
<dt>iosqqid</dt> 
<dd>I/O Submission Queue Identifier (IOSQQID)</dd> 
<dt>iosqcqid</dt> 
<dd>I/O Completion Queue Identifier (IOSQCQID)</dd> 
<dt>iosqa</dt> 
<dd>I/O Submission Queue Attributes (IOSQA)</dd> 
<dt>iosqhp</dt> 
<dd>I/O Submission Queue Head Pointer (IOSQHP)</dd> 
<dt>iosqtp</dt> 
<dd>I/O Submission Queue Tail Pointer (IOSQTP)</dd> 
<dt>rsvd20</dt> 
<dd>Reserved</dd>
</dl>
