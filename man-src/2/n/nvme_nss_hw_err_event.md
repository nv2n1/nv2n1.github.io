---
title: "nvme_nss_hw_err_event(2)"
name: "nvme_nss_hw_err_event"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_nss_hw_err_event/"
description: "struct nvme_nss_hw_err_event – NVM Subsystem Hardware Error Event"
---

<p>struct nvme_nss_hw_err_event – NVM Subsystem Hardware Error Event</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_nss_hw_err_event {
__le16 nss_hw_err_event_code;
__u8 rsvd2[2];
__u8 *add_hw_err_info;
};</code></pre><h2>Members</h2>
<dl> 
<dt>nss_hw_err_event_code</dt> 
<dd>NVM Subsystem Hardware Error Event Code</dd> 
<dt>rsvd2</dt> 
<dd>Reserved</dd> 
<dt>add_hw_err_info</dt> 
<dd>Additional Hardware Error Information</dd>
</dl>
