---
title: "nvme_mi_aem_occ_data(2)"
name: "nvme_mi_aem_occ_data"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_occ_data/"
description: "struct nvme_mi_aem_occ_data – AEM Message definition."
---

<p>struct nvme_mi_aem_occ_data – AEM Message definition.</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_aem_occ_data {
__u8 aelhlen;
__u8 aeosil;
__u8 aeovsil;
struct {
__u8 aeoi;
__le32 aeocidi;
__u8 aessi;
} aeoui;
};</code></pre><h2>Members</h2>
<dl> 
<dt>aelhlen</dt> 
<dd>AE Occurrence Header Length</dd> 
<dt>aeosil</dt> 
<dd>AE Occurrence Specific Info Length</dd> 
<dt>aeovsil</dt> 
<dd>AE Occurrence Vendor Specific Info Length</dd> 
<dt>aeoui</dt> 
<dd>AE Occurrence Unique ID made up of other subfields</dd>
</dl> <h2>Description</h2>
<p>A single entry of ae occurrence data that comes with an nvme_aem_msg. Following this structure is variable length AEOSI (occurrence specific info) and variable length AEVSI (vendor specific info). The length of AEOSI is specified by aeosil and the length of AEVSI is specified by AEVSI. Neither field is mandatory and shall be omitted if their length parameter is set to zero.</p>
