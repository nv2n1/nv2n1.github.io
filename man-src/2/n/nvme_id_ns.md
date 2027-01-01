---
title: "nvme_id_ns(2)"
name: "nvme_id_ns"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ns/"
description: "struct nvme_id_ns – Identify Namespace data structure"
---

<p>struct nvme_id_ns – Identify Namespace data structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_id_ns {
__le64 nsze;
__le64 ncap;
__le64 nuse;
__u8 nsfeat;
__u8 nlbaf;
__u8 flbas;
__u8 mc;
__u8 dpc;
__u8 dps;
__u8 nmic;
__u8 rescap;
__u8 fpi;
__u8 dlfeat;
__le16 nawun;
__le16 nawupf;
__le16 nacwu;
__le16 nabsn;
__le16 nabo;
__le16 nabspf;
__le16 noiob;
__u8 nvmcap[16];
__le16 npwg;
__le16 npwa;
__le16 npdg;
__le16 npda;
__le16 nows;
__le16 mssrl;
__le32 mcl;
__u8 msrc;
__u8 kpios;
__u8 nulbaf;
__u8 rsvd83;
__le32 kpiodaag;
__u8 rsvd88[4];
__le32 anagrpid;
__u8 rsvd96[3];
__u8 nsattr;
__le16 nvmsetid;
__le16 endgid;
__u8 nguid[16];
__u8 eui64[8];
struct nvme_lbaf lbaf[64];
__u8 vs[3712];
};</code></pre><h2>Members</h2>
<dl> 
<dt>nsze</dt> 
<dd>Namespace Size indicates the total size of the namespace in logical blocks. The number of logical blocks is based on the formatted LBA size.</dd> 
<dt>ncap</dt> 
<dd>Namespace Capacity indicates the maximum number of logical blocks that may be allocated in the namespace at any point in time. The number of logical blocks is based on the formatted LBA size.</dd> 
<dt>nuse</dt> 
<dd>Namespace Utilization indicates the current number of logical blocks allocated in the namespace. This field is smaller than or equal to the Namespace Capacity. The number of logical blocks is based on the formatted LBA size.</dd> 
<dt>nsfeat</dt> 
<dd>Namespace Features, see <i>enum nvme_id_nsfeat</i>.</dd> 
<dt>nlbaf</dt> 
<dd>Number of LBA Formats defines the number of supported LBA data size and metadata size combinations supported by the namespace and the highest possible index to <i>struct nvme_id_ns</i>.lbaf.</dd> 
<dt>flbas</dt> 
<dd>Formatted LBA Size, see <i>enum nvme_id_ns_flbas</i>.</dd> 
<dt>mc</dt> 
<dd>Metadata Capabilities, see <i>enum nvme_id_ns_mc</i>.</dd> 
<dt>dpc</dt> 
<dd>End-to-end Data Protection Capabilities, see <i>enum nvme_id_ns_dpc</i>.</dd> 
<dt>dps</dt> 
<dd>End-to-end Data Protection Type Settings, see <i>enum nvme_id_ns_dps</i>.</dd> 
<dt>nmic</dt> 
<dd>Namespace Multi-path I/O and Namespace Sharing Capabilities, see <i>enum nvme_id_ns_nmic</i>.</dd> 
<dt>rescap</dt> 
<dd>Reservation Capabilities, see <i>enum nvme_id_ns_rescap</i>.</dd> 
<dt>fpi</dt> 
<dd>Format Progress Indicator, see <i>enum nvme_nd_ns_fpi</i>.</dd> 
<dt>dlfeat</dt> 
<dd>Deallocate Logical Block Features, see <i>enum nvme_id_ns_dlfeat</i>.</dd> 
<dt>nawun</dt> 
<dd>Namespace Atomic Write Unit Normal indicates the namespace specific size of the write operation guaranteed to be written atomically to the NVM during normal operation.</dd> 
<dt>nawupf</dt> 
<dd>Namespace Atomic Write Unit Power Fail indicates the namespace specific size of the write operation guaranteed to be written atomically to the NVM during a power fail or error condition.</dd> 
<dt>nacwu</dt> 
<dd>Namespace Atomic Compare &amp; Write Unit indicates the namespace specific size of the write operation guaranteed to be written atomically to the NVM for a Compare and Write fused command.</dd> 
<dt>nabsn</dt> 
<dd>Namespace Atomic Boundary Size Normal indicates the atomic boundary size for this namespace for the NAWUN value. This field is specified in logical blocks.</dd> 
<dt>nabo</dt> 
<dd>Namespace Atomic Boundary Offset indicates the LBA on this namespace where the first atomic boundary starts.</dd> 
<dt>nabspf</dt> 
<dd>Namespace Atomic Boundary Size Power Fail indicates the atomic boundary size for this namespace specific to the Namespace Atomic Write Unit Power Fail value. This field is specified in logical blocks.</dd> 
<dt>noiob</dt> 
<dd>Namespace Optimal I/O Boundary indicates the optimal I/O boundary for this namespace. This field is specified in logical blocks. The host should construct Read and Write commands that do not cross the I/O boundary to achieve optimal performance.</dd> 
<dt>nvmcap</dt> 
<dd>NVM Capacity indicates the total size of the NVM allocated to this namespace. The value is in bytes.</dd> 
<dt>npwg</dt> 
<dd>Namespace Preferred Write Granularity indicates the smallest recommended write granularity in logical blocks for this namespace. This is a 0's based value.</dd> 
<dt>npwa</dt> 
<dd>Namespace Preferred Write Alignment indicates the recommended write alignment in logical blocks for this namespace. This is a 0's based value.</dd> 
<dt>npdg</dt> 
<dd>Namespace Preferred Deallocate Granularity indicates the recommended granularity in logical blocks for the Dataset Management command with the Attribute - Deallocate bit.</dd> 
<dt>npda</dt> 
<dd>Namespace Preferred Deallocate Alignment indicates the recommended alignment in logical blocks for the Dataset Management command with the Attribute - Deallocate bit</dd> 
<dt>nows</dt> 
<dd>Namespace Optimal Write Size indicates the size in logical blocks for optimal write performance for this namespace. This is a 0's based value.</dd> 
<dt>mssrl</dt> 
<dd>Maximum Single Source Range Length indicates the maximum number of logical blocks that may be specified in each valid Source Range field of a Copy command.</dd> 
<dt>mcl</dt> 
<dd>Maximum Copy Length indicates the maximum number of logical blocks that may be specified in a Copy command.</dd> 
<dt>msrc</dt> 
<dd>Maximum Source Range Count indicates the maximum number of Source Range entries that may be used to specify source data in a Copy command. This is a 0’s based value.</dd> 
<dt>kpios</dt> 
<dd>Key Per I/O Status indicates namespace Key Per I/O capability status.</dd> 
<dt>nulbaf</dt> 
<dd>Number of Unique Capability LBA Formats defines the number of supported user data size and metadata size combinations supported by the namespace that may not share the same capabilities. LBA formats shall be allocated in order and packed sequentially.</dd> 
<dt>rsvd83</dt> 
<dd>Reserved</dd> 
<dt>kpiodaag</dt> 
<dd>Key Per I/O Data Access Alignment and Granularity indicates the alignment and granularity in logical blocks that is required for commands that support a KPIOTAG value in the CETYPE field.</dd> 
<dt>rsvd88</dt> 
<dd>Reserved</dd> 
<dt>anagrpid</dt> 
<dd>ANA Group Identifier indicates the ANA Group Identifier of the ANA group of which the namespace is a member.</dd> 
<dt>rsvd96</dt> 
<dd>Reserved</dd> 
<dt>nsattr</dt> 
<dd>Namespace Attributes, see <i>enum nvme_id_ns_attr</i>.</dd> 
<dt>nvmsetid</dt> 
<dd>NVM Set Identifier indicates the NVM Set with which this namespace is associated.</dd> 
<dt>endgid</dt> 
<dd>Endurance Group Identifier indicates the Endurance Group with which this namespace is associated.</dd> 
<dt>nguid</dt> 
<dd>Namespace Globally Unique Identifier contains a 128-bit value that is globally unique and assigned to the namespace when the namespace is created. This field remains fixed throughout the life of the namespace and is preserved across namespace and controller operations</dd> 
<dt>eui64</dt> 
<dd>IEEE Extended Unique Identifier contains a 64-bit IEEE Extended Unique Identifier (EUI-64) that is globally unique and assigned to the namespace when the namespace is created. This field remains fixed throughout the life of the namespace and is preserved across namespace and controller operations</dd> 
<dt>lbaf</dt> 
<dd>LBA Format, see <i>struct nvme_lbaf</i>.</dd> 
<dt>vs</dt> 
<dd>Vendor Specific</dd>
</dl>
