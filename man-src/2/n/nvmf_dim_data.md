---
title: "nvmf_dim_data(2)"
name: "nvmf_dim_data"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_dim_data/"
description: "struct nvmf_dim_data – Discovery Information Management (DIM) – Data"
---

<p>struct nvmf_dim_data – Discovery Information Management (DIM) - Data</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvmf_dim_data {
__le32 tdl;
__u8 rsvd4[4];
__le64 nument;
__le16 entfmt;
__le16 etype;
__u8 portlcl;
__u8 rsvd21;
__le16 ektype;
char eid[NVME_NQN_LENGTH];
char ename[NVMF_ENAME_LEN];
char ever[NVMF_EVER_LEN];
__u8 rsvd600[424];
union nvmf_die die[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>tdl</dt> 
<dd>Total Data Length</dd> 
<dt>rsvd4</dt> 
<dd>Reserved</dd> 
<dt>nument</dt> 
<dd>Number of entries</dd> 
<dt>entfmt</dt> 
<dd>Entry Format (<i>enum nvmf_dim_entfmt</i>)</dd> 
<dt>etype</dt> 
<dd>Entity Type (<i>enum nvmf_dim_etype</i>)</dd> 
<dt>portlcl</dt> 
<dd>Port Local</dd> 
<dt>rsvd21</dt> 
<dd>Reserved</dd> 
<dt>ektype</dt> 
<dd>Entry Key Type</dd> 
<dt>eid</dt> 
<dd>Entity Identifier (e.g. Host NQN)</dd> 
<dt>ename</dt> 
<dd>Entity Name (e.g. hostname)</dd> 
<dt>ever</dt> 
<dd>Entity Version (e.g. OS Name/Version)</dd> 
<dt>rsvd600</dt> 
<dd>Reserved</dd> 
<dt>die</dt> 
<dd>Discovery Information Entry (see <i>nument</i> above)</dd>
</dl>
