---
title: "nvme_ns_mgmt_host_sw_specified(2)"
name: "nvme_ns_mgmt_host_sw_specified"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_mgmt_host_sw_specified/"
description: "struct nvme_ns_mgmt_host_sw_specified – Namespace management Host Software Specified Fields."
---

<p>struct nvme_ns_mgmt_host_sw_specified – Namespace management Host Software Specified Fields.</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_ns_mgmt_host_sw_specified {
__le64 nsze;
__le64 ncap;
__u8 rsvd16[10];
__u8 flbas;
__u8 rsvd27[2];
__u8 dps;
__u8 nmic;
__u8 rsvd31[61];
__le32 anagrpid;
__u8 rsvd96[4];
__le16 nvmsetid;
__le16 endgid;
__u8 rsvd104[280];
__le64 lbstm;
__le16 nphndls;
__u8 rsvd394[105];
union {
__u8 rsvd499[13];
struct {
__u8 znsco;
__le32 rar;
__le32 ror;
__le32 rnumzrwa;
} zns;
};
__le16 phndl[128];
__u8 rsvd768[3328];
};</code></pre><h2>Members</h2>
<dl> 
<dt>nsze</dt> 
<dd>Namespace Size indicates the total size of the namespace in logical blocks. The number of logical blocks is based on the formatted LBA size.</dd> 
<dt>ncap</dt> 
<dd>Namespace Capacity indicates the maximum number of logical blocks that may be allocated in the namespace at any point in time. The number of logical blocks is based on the formatted LBA size.</dd> 
<dt>rsvd16</dt> 
<dd>Reserved</dd> 
<dt>flbas</dt> 
<dd>Formatted LBA Size, see <i>enum nvme_id_ns_flbas</i>.</dd> 
<dt>rsvd27</dt> 
<dd>Reserved</dd> 
<dt>dps</dt> 
<dd>End-to-end Data Protection Type Settings, see <i>enum nvme_id_ns_dps</i>.</dd> 
<dt>nmic</dt> 
<dd>Namespace Multi-path I/O and Namespace Sharing Capabilities, see <i>enum nvme_id_ns_nmic</i>.</dd> 
<dt>rsvd31</dt> 
<dd>Reserved</dd> 
<dt>anagrpid</dt> 
<dd>ANA Group Identifier indicates the ANA Group Identifier of the ANA group of which the namespace is a member.</dd> 
<dt>rsvd96</dt> 
<dd>Reserved</dd> 
<dt>nvmsetid</dt> 
<dd>NVM Set Identifier indicates the NVM Set with which this namespace is associated.</dd> 
<dt>endgid</dt> 
<dd>Endurance Group Identifier indicates the Endurance Group with which this namespace is associated.</dd> 
<dt>rsvd104</dt> 
<dd>Reserved</dd> 
<dt>lbstm</dt> 
<dd>Logical Block Storage Tag Mask Identifies the mask for the Storage Tag field for the protection information</dd> 
<dt>nphndls</dt> 
<dd>Number of Placement Handles specifies the number of Placement Handles included in the Placement Handle List</dd> 
<dt>rsvd394</dt> 
<dd>Reserved</dd> 
<dt>{unnamed_union}</dt> 
<dd>anonymous</dd> 
<dt>rsvd499</dt> 
<dd>Reserved for I/O Command Sets that extend this specification.</dd> 
<dt>zns</dt> 
<dd>rsvd499( Zoned Namespace Command Set specific field )</dd> 
<dt>phndl</dt> 
<dd>Placement Handle Associated RUH : This field specifies the Reclaim Unit Handle Identifier to be associated with the Placement Handle value. If the Flexible Data Placement capability is not supported or not enabled in specified Endurance Group, then the controller shall ignore this field.</dd> 
<dt>rsvd768</dt> 
<dd>Reserved</dd>
</dl>
