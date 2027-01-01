---
title: "nvmf_ext_die(2)"
name: "nvmf_ext_die"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_ext_die/"
description: "struct nvmf_ext_die – Extended Discovery Information Entry (DIE)"
---

<p>struct nvmf_ext_die – Extended Discovery Information Entry (DIE)</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvmf_ext_die {
__u8 trtype;
__u8 adrfam;
__u8 subtype;
__u8 treq;
__le16 portid;
__le16 cntlid;
__le16 asqsz;
__u8 rsvd10[22];
char trsvcid[NVMF_TRSVCID_SIZE];
__u8 resv64[192];
char nqn[NVME_NQN_LENGTH];
char traddr[NVMF_TRADDR_SIZE];
union nvmf_tsas tsas;
__le32 tel;
__le16 numexat;
__u8 resv1030[2];
struct nvmf_ext_attr exat[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>trtype</dt> 
<dd>Transport Type (<i>enum nvmf_trtype</i>)</dd> 
<dt>adrfam</dt> 
<dd>Address Family (<i>enum nvmf_addr_family</i>)</dd> 
<dt>subtype</dt> 
<dd>Subsystem Type (<i>enum nvme_subsys_type</i>)</dd> 
<dt>treq</dt> 
<dd>Transport Requirements (<i>enum nvmf_treq</i>)</dd> 
<dt>portid</dt> 
<dd>Port ID</dd> 
<dt>cntlid</dt> 
<dd>Controller ID</dd> 
<dt>asqsz</dt> 
<dd>Admin Max SQ Size</dd> 
<dt>rsvd10</dt> 
<dd>Reserved</dd> 
<dt>trsvcid</dt> 
<dd>Transport Service Identifier</dd> 
<dt>resv64</dt> 
<dd>Reserved</dd> 
<dt>nqn</dt> 
<dd>NVM Qualified Name</dd> 
<dt>traddr</dt> 
<dd>Transport Address</dd> 
<dt>tsas</dt> 
<dd>Transport Specific Address Subtype (<i>union nvmf_tsas</i>)</dd> 
<dt>tel</dt> 
<dd>Total Entry Length</dd> 
<dt>numexat</dt> 
<dd>Number of Extended Attributes</dd> 
<dt>resv1030</dt> 
<dd>Reserved</dd> 
<dt>exat</dt> 
<dd>Extended Attributes 0 (<i>struct nvmf_ext_attr</i>)</dd>
</dl>
