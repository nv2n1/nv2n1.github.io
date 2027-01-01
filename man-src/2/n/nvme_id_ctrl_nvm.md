---
title: "nvme_id_ctrl_nvm(2)"
name: "nvme_id_ctrl_nvm"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_nvm/"
description: "struct nvme_id_ctrl_nvm – I/O Command Set Specific Identify Controller data structure"
---

<p>struct nvme_id_ctrl_nvm – I/O Command Set Specific Identify Controller data structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_id_ctrl_nvm {
__u8 vsl;
__u8 wzsl;
__u8 wusl;
__u8 dmrl;
__le32 dmrsl;
__le64 dmsl;
__u8 kpiocap;
__u8 wzdsl;
__le16 aocs;
__le32 ver;
__u8 lbamqf;
__u8 rsvd25[4071];
};</code></pre><h2>Members</h2>
<dl> 
<dt>vsl</dt> 
<dd>Verify Size Limit</dd> 
<dt>wzsl</dt> 
<dd>Write Zeroes Size Limit</dd> 
<dt>wusl</dt> 
<dd>Write Uncorrectable Size Limit</dd> 
<dt>dmrl</dt> 
<dd>Dataset Management Ranges Limit</dd> 
<dt>dmrsl</dt> 
<dd>Dataset Management Range Size Limit</dd> 
<dt>dmsl</dt> 
<dd>Dataset Management Size Limit</dd> 
<dt>kpiocap</dt> 
<dd>Key Per I/O Capabilities</dd> 
<dt>wzdsl</dt> 
<dd>Write Zeroes With Deallocate Size Limit</dd> 
<dt>aocs</dt> 
<dd>Admin Optional Command Support</dd> 
<dt>ver</dt> 
<dd>Version</dd> 
<dt>lbamqf</dt> 
<dd>LBA Migration Queue Format</dd> 
<dt>rsvd25</dt> 
<dd>Reserved</dd>
</dl>
