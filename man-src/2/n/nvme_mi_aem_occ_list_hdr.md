---
title: "nvme_mi_aem_occ_list_hdr(2)"
name: "nvme_mi_aem_occ_list_hdr"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_occ_list_hdr/"
description: "struct nvme_mi_aem_occ_list_hdr – AE occurrence list header"
---

<p>struct nvme_mi_aem_occ_list_hdr – AE occurrence list header</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_aem_occ_list_hdr {
__u8 numaeo;
__u8 aelver;
__u8 aeolli[3];
__u8 aeolhl;
__u8 aemti;
};</code></pre><h2>Members</h2>
<dl> 
<dt>numaeo</dt> 
<dd>Number of AE Occurrence Data Structures</dd> 
<dt>aelver</dt> 
<dd>AE Occurrence List Version Number</dd> 
<dt>aeolli</dt> 
<dd>AE Occurrence List Length Info (AEOLLI)</dd> 
<dt>aeolhl</dt> 
<dd>AE Occurrence List Header Length (shall be set to 7)</dd> 
<dt>aemti</dt> 
<dd>AEM Transmission Info</dd>
</dl> <h2>Description</h2>
<p>The header for the occurrence list. numaeo defines how many nvme_mi_aem_occ_data structures (including variable payaloads) are included. Following this header is each of the numaeo occurrence data structures.</p>
