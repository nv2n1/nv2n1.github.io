---
title: "nvme_resv_notification_log(2)"
name: "nvme_resv_notification_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_resv_notification_log/"
description: "struct nvme_resv_notification_log – Reservation Notification Log"
---

<p>struct nvme_resv_notification_log – Reservation Notification Log</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_resv_notification_log {
__le64 lpc;
__u8 rnlpt;
__u8 nalp;
__u8 rsvd9[2];
__le32 nsid;
__u8 rsvd16[48];
};</code></pre><h2>Members</h2>
<dl> 
<dt>lpc</dt> 
<dd>Log Page Count</dd> 
<dt>rnlpt</dt> 
<dd>See <i>enum nvme_resv_notify_rnlpt</i>.</dd> 
<dt>nalp</dt> 
<dd>Number of Available Log Pages</dd> 
<dt>rsvd9</dt> 
<dd>Reserved</dd> 
<dt>nsid</dt> 
<dd>Namespace ID</dd> 
<dt>rsvd16</dt> 
<dd>Reserved</dd>
</dl>
