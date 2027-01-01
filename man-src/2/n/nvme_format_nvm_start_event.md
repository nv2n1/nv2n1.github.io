---
title: "nvme_format_nvm_start_event(2)"
name: "nvme_format_nvm_start_event"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_format_nvm_start_event/"
description: "struct nvme_format_nvm_start_event – Format NVM Start Event Data"
---

<p>struct nvme_format_nvm_start_event – Format NVM Start Event Data</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_format_nvm_start_event {
__le32 nsid;
__u8 fna;
__u8 rsvd5[3];
__le32 format_nvm_cdw10;
};</code></pre><h2>Members</h2>
<dl> 
<dt>nsid</dt> 
<dd>Namespace Identifier</dd> 
<dt>fna</dt> 
<dd>Format NVM Attributes</dd> 
<dt>rsvd5</dt> 
<dd>Reserved</dd> 
<dt>format_nvm_cdw10</dt> 
<dd>Format NVM CDW10</dd>
</dl>
