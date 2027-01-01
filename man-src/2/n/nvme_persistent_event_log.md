---
title: "nvme_persistent_event_log(2)"
name: "nvme_persistent_event_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_persistent_event_log/"
description: "struct nvme_persistent_event_log – Persistent Event Log"
---

<p>struct nvme_persistent_event_log – Persistent Event Log</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_persistent_event_log {
__u8 lid;
__u8 rsvd1[3];
__le32 tnev;
__le64 tll;
__u8 rv;
__u8 rsvd17;
__le16 lhl;
__le64 ts;
__u8 poh[16];
__le64 pcc;
__le16 vid;
__le16 ssvid;
char sn[20];
char mn[40];
char subnqn[NVME_NQN_LENGTH];
__le16 gen_number;
__le32 rci;
__u8 rsvd378[102];
__u8 seb[32];
};</code></pre><h2>Members</h2>
<dl> 
<dt>lid</dt> 
<dd>Log Identifier</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd> 
<dt>tnev</dt> 
<dd>Total Number of Events</dd> 
<dt>tll</dt> 
<dd>Total Log Length</dd> 
<dt>rv</dt> 
<dd>Log Revision</dd> 
<dt>rsvd17</dt> 
<dd>Reserved</dd> 
<dt>lhl</dt> 
<dd>Log Header Length</dd> 
<dt>ts</dt> 
<dd>Timestamp</dd> 
<dt>poh</dt> 
<dd>Power on Hours</dd> 
<dt>pcc</dt> 
<dd>Power Cycle Count</dd> 
<dt>vid</dt> 
<dd>PCI Vendor ID</dd> 
<dt>ssvid</dt> 
<dd>PCI Subsystem Vendor ID</dd> 
<dt>sn</dt> 
<dd>Serial Number</dd> 
<dt>mn</dt> 
<dd>Model Number</dd> 
<dt>subnqn</dt> 
<dd>NVM Subsystem NVMe Qualified Name</dd> 
<dt>gen_number</dt> 
<dd>Generation Number</dd> 
<dt>rci</dt> 
<dd>Reporting Context Information</dd> 
<dt>rsvd378</dt> 
<dd>Reserved</dd> 
<dt>seb</dt> 
<dd>Supported Events Bitmap</dd>
</dl>
