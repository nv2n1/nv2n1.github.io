---
title: "nvme_power_on_reset_info_list(2)"
name: "nvme_power_on_reset_info_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_power_on_reset_info_list/"
description: "struct nvme_power_on_reset_info_list – Controller Reset Information"
---

<p>struct nvme_power_on_reset_info_list – Controller Reset Information</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_power_on_reset_info_list {
__le16 cid;
__u8 fw_act;
__u8 op_in_prog;
__u8 rsvd4[12];
__le32 ctrl_power_cycle;
__le64 power_on_ml_seconds;
__le64 ctrl_time_stamp;
};</code></pre><h2>Members</h2>
<dl> 
<dt>cid</dt> 
<dd>Controller ID</dd> 
<dt>fw_act</dt> 
<dd>Firmware Activation</dd> 
<dt>op_in_prog</dt> 
<dd>Operation in Progress</dd> 
<dt>rsvd4</dt> 
<dd>Reserved</dd> 
<dt>ctrl_power_cycle</dt> 
<dd>Controller Power Cycle</dd> 
<dt>power_on_ml_seconds</dt> 
<dd>Power on milliseconds</dd> 
<dt>ctrl_time_stamp</dt> 
<dd>Controller Timestamp</dd>
</dl>
