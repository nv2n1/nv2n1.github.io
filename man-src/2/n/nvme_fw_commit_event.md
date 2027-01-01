---
title: "nvme_fw_commit_event(2)"
name: "nvme_fw_commit_event"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fw_commit_event/"
description: "struct nvme_fw_commit_event – Firmware Commit Event Data"
---

<p>struct nvme_fw_commit_event – Firmware Commit Event Data</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_fw_commit_event {
__le64 old_fw_rev;
__le64 new_fw_rev;
__u8 fw_commit_action;
__u8 fw_slot;
__u8 sct_fw;
__u8 sc_fw;
__le16 vndr_assign_fw_commit_rc;
};</code></pre><h2>Members</h2>
<dl> 
<dt>old_fw_rev</dt> 
<dd>Old Firmware Revision</dd> 
<dt>new_fw_rev</dt> 
<dd>New Firmware Revision</dd> 
<dt>fw_commit_action</dt> 
<dd>Firmware Commit Action</dd> 
<dt>fw_slot</dt> 
<dd>Firmware Slot</dd> 
<dt>sct_fw</dt> 
<dd>Status Code Type for Firmware Commit Command</dd> 
<dt>sc_fw</dt> 
<dd>Status Returned for Firmware Commit Command</dd> 
<dt>vndr_assign_fw_commit_rc</dt> 
<dd>Vendor Assigned Firmware Commit Result Code</dd>
</dl>
