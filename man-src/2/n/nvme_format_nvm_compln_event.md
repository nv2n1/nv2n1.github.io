---
title: "nvme_format_nvm_compln_event(2)"
name: "nvme_format_nvm_compln_event"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_format_nvm_compln_event/"
description: "struct nvme_format_nvm_compln_event – Format NVM Completion Event Data"
---

<p>struct nvme_format_nvm_compln_event – Format NVM Completion Event Data</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_format_nvm_compln_event {
__le32 nsid;
__u8 smallest_fpi;
__u8 format_nvm_status;
__le16 compln_info;
__le32 status_field;
};</code></pre><h2>Members</h2>
<dl> 
<dt>nsid</dt> 
<dd>Namespace Identifier</dd> 
<dt>smallest_fpi</dt> 
<dd>Smallest Format Progress Indicator</dd> 
<dt>format_nvm_status</dt> 
<dd>Format NVM Status</dd> 
<dt>compln_info</dt> 
<dd>Completion Information</dd> 
<dt>status_field</dt> 
<dd>Status Field</dd>
</dl>
