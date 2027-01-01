---
title: "nvme_eom_lane_desc(2)"
name: "nvme_eom_lane_desc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_eom_lane_desc/"
description: "struct nvme_eom_lane_desc – EOM Lane Descriptor"
---

<p>struct nvme_eom_lane_desc – EOM Lane Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_eom_lane_desc {
__u8 rsvd0;
__u8 mstatus;
__u8 lane;
__u8 eye;
__le16 top;
__le16 bottom;
__le16 left;
__le16 right;
__le16 nrows;
__le16 ncols;
__le16 edlen;
__u8 rsvd18[14];
__u8 eye_desc[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>rsvd0</dt> 
<dd>Reserved</dd> 
<dt>mstatus</dt> 
<dd>Measurement Status</dd> 
<dt>lane</dt> 
<dd>Lane number</dd> 
<dt>eye</dt> 
<dd>Eye number</dd> 
<dt>top</dt> 
<dd>Absolute number of rows from center to top edge of eye</dd> 
<dt>bottom</dt> 
<dd>Absolute number of rows from center to bottom edge of eye</dd> 
<dt>left</dt> 
<dd>Absolute number of rows from center to left edge of eye</dd> 
<dt>right</dt> 
<dd>Absolute number of rows from center to right edge of eye</dd> 
<dt>nrows</dt> 
<dd>Number of Rows</dd> 
<dt>ncols</dt> 
<dd>Number of Columns</dd> 
<dt>edlen</dt> 
<dd>Eye Data Length</dd> 
<dt>rsvd18</dt> 
<dd>Reserved</dd> 
<dt>eye_desc</dt> 
<dd>Printable Eye, Eye Data, and any Padding</dd>
</dl>
