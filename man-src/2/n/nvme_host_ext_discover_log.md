---
title: "nvme_host_ext_discover_log(2)"
name: "nvme_host_ext_discover_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_host_ext_discover_log/"
description: "struct nvme_host_ext_discover_log – Host Extended Discovery Log"
---

<p>struct nvme_host_ext_discover_log – Host Extended Discovery Log</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_host_ext_discover_log {
__u8 trtype;
__u8 adrfam;
__u8 rsvd2[8];
__le16 eflags;
__u8 rsvd12[244];
char hostnqn[NVME_NQN_LENGTH];
char traddr[NVMF_TRADDR_SIZE];
union nvmf_tsas tsas;
__le32 tel;
__le16 numexat;
__u8 rsvd1030[2];
struct nvmf_ext_attr exat[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>trtype</dt> 
<dd>Transport Type</dd> 
<dt>adrfam</dt> 
<dd>Address Family</dd> 
<dt>rsvd2</dt> 
<dd>Reserved</dd> 
<dt>eflags</dt> 
<dd>Entry Flags</dd> 
<dt>rsvd12</dt> 
<dd>Reserved</dd> 
<dt>hostnqn</dt> 
<dd>Host NVMe Qualified Name</dd> 
<dt>traddr</dt> 
<dd>Transport Address</dd> 
<dt>tsas</dt> 
<dd>Transport Specific Address Subtype</dd> 
<dt>tel</dt> 
<dd>Total Entry Length</dd> 
<dt>numexat</dt> 
<dd>Number of Extended Attributes</dd> 
<dt>rsvd1030</dt> 
<dd>Reserved</dd> 
<dt>exat</dt> 
<dd>Extended Attributes List</dd>
</dl>
