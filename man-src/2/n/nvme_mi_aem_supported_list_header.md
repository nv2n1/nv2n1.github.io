---
title: "nvme_mi_aem_supported_list_header(2)"
name: "nvme_mi_aem_supported_list_header"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_supported_list_header/"
description: "struct nvme_mi_aem_supported_list_header – Asynchronous Event Supported List Header."
---

<p>struct nvme_mi_aem_supported_list_header – Asynchronous Event Supported List Header.</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_aem_supported_list_header {
__u8 numaes;
__u8 aeslver;
__le16 aest;
__u8 aeslhl;
};</code></pre><h2>Members</h2>
<dl> 
<dt>numaes</dt> 
<dd>Number of AE supported data structures that follow the header</dd> 
<dt>aeslver</dt> 
<dd>AE Supported List Version</dd> 
<dt>aest</dt> 
<dd>AE Supported list length (including this header)</dd> 
<dt>aeslhl</dt> 
<dd>AE Supported list header length</dd>
</dl> <h2>Description</h2>
<p>This header preceeds a number, (<i>numaes</i>), of AE supported data structures</p>
