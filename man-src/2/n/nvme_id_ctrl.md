---
title: "nvme_id_ctrl(2)"
name: "nvme_id_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl/"
description: "struct nvme_id_ctrl – Identify Controller data structure"
---

<p>struct nvme_id_ctrl – Identify Controller data structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_id_ctrl {
__le16 vid;
__le16 ssvid;
char sn[20];
char mn[40];
char fr[8];
__u8 rab;
__u8 ieee[3];
__u8 cmic;
__u8 mdts;
__le16 cntlid;
__le32 ver;
__le32 rtd3r;
__le32 rtd3e;
__le32 oaes;
__le32 ctratt;
__le16 rrls;
__u8 bpcap;
__u8 rsvd103;
__le32 nssl;
__u8 rsvd108[2];
__u8 plsi;
__u8 cntrltype;
__u8 fguid[16];
__le16 crdt1;
__le16 crdt2;
__le16 crdt3;
__u8 crcap;
__u8 rsvd135[118];
__u8 nvmsr;
__u8 vwci;
__u8 mec;
__le16 oacs;
__u8 acl;
__u8 aerl;
__u8 frmw;
__u8 lpa;
__u8 elpe;
__u8 npss;
__u8 avscc;
__u8 apsta;
__le16 wctemp;
__le16 cctemp;
__le16 mtfa;
__le32 hmpre;
__le32 hmmin;
__u8 tnvmcap[16];
__u8 unvmcap[16];
__le32 rpmbs;
__le16 edstt;
__u8 dsto;
__u8 fwug;
__le16 kas;
__le16 hctma;
__le16 mntmt;
__le16 mxtmt;
__le32 sanicap;
__le32 hmminds;
__le16 hmmaxd;
__le16 nsetidmax;
__le16 endgidmax;
__u8 anatt;
__u8 anacap;
__le32 anagrpmax;
__le32 nanagrpid;
__le32 pels;
__le16 domainid;
__u8 kpioc;
__u8 rsvd359;
__le16 mptfawr;
__u8 rsvd362[6];
__u8 megcap[16];
__u8 tmpthha;
__u8 rsvd385;
__le16 cqt;
__u8 rsvd388[124];
__u8 sqes;
__u8 cqes;
__le16 maxcmd;
__le32 nn;
__le16 oncs;
__le16 fuses;
__u8 fna;
__u8 vwc;
__le16 awun;
__le16 awupf;
__u8 icsvscc;
__u8 nwpc;
__le16 acwu;
__le16 ocfs;
__le32 sgls;
__le32 mnan;
__u8 maxdna[16];
__le32 maxcna;
__le32 oaqd;
__u8 rhiri;
__u8 hirt;
__le16 cmmrtd;
__le16 nmmrtd;
__u8 minmrtg;
__u8 maxmrtg;
__u8 trattr;
__u8 rsvd577;
__le16 mcudmq;
__le16 mnsudmq;
__le16 mcmr;
__le16 nmcmr;
__le16 mcdqpc;
__u8 rsvd588[180];
char subnqn[NVME_NQN_LENGTH];
__u8 rsvd1024[768];
__le32 ioccsz;
__le32 iorcsz;
__le16 icdoff;
__u8 fcatt;
__u8 msdbd;
__le16 ofcs;
__u8 dctype;
__u8 rsvd1807[241];
struct nvme_id_psd psd[32];
__u8 vs[1024];
};</code></pre><h2>Members</h2>
<dl> 
<dt>vid</dt> 
<dd>PCI Vendor ID, the company vendor identifier that is assigned by the PCI SIG.</dd> 
<dt>ssvid</dt> 
<dd>PCI Subsystem Vendor ID, the company vendor identifier that is assigned by the PCI SIG for the subsystem.</dd> 
<dt>sn</dt> 
<dd>Serial Number in ASCII</dd> 
<dt>mn</dt> 
<dd>Model Number in ASCII</dd> 
<dt>fr</dt> 
<dd>Firmware Revision in ASCII, the currently active firmware revision for the NVM subsystem</dd> 
<dt>rab</dt> 
<dd>Recommended Arbitration Burst, reported as a power of two</dd> 
<dt>ieee</dt> 
<dd>IEEE assigned Organization Unique Identifier</dd> 
<dt>cmic</dt> 
<dd>Controller Multipath IO and Namespace Sharing Capabilities of the controller and NVM subsystem. See <i>enum nvme_id_ctrl_cmic</i>.</dd> 
<dt>mdts</dt> 
<dd>Max Data Transfer Size is the largest data transfer size. The host should not submit a command that exceeds this maximum data transfer size. The value is in units of the minimum memory page size (CAP.MPSMIN) and is reported as a power of two</dd> 
<dt>cntlid</dt> 
<dd>Controller ID, the NVM subsystem unique controller identifier associated with the controller.</dd> 
<dt>ver</dt> 
<dd>Version, this field contains the value reported in the Version register, or property (see <i>enum nvme_registers</i> NVME_REG_VS).</dd> 
<dt>rtd3r</dt> 
<dd>RTD3 Resume Latency, the expected latency in microseconds to resume from Runtime D3</dd> 
<dt>rtd3e</dt> 
<dd>RTD3 Exit Latency, the typical latency in microseconds to enter Runtime D3.</dd> 
<dt>oaes</dt> 
<dd>Optional Async Events Supported, see <i>enum</i> nvme_id_ctrl_oaes.</dd> 
<dt>ctratt</dt> 
<dd>Controller Attributes, see <i>enum</i> nvme_id_ctrl_ctratt.</dd> 
<dt>rrls</dt> 
<dd>Read Recovery Levels. If a bit is set, then the corresponding Read Recovery Level is supported. If a bit is cleared, then the corresponding Read Recovery Level is not supported.</dd> 
<dt>bpcap</dt> 
<dd>Boot Partition Capabilities, see <i>enum nvme_id_ctrl_bpcap</i>.</dd> 
<dt>rsvd103</dt> 
<dd>Reserved</dd> 
<dt>nssl</dt> 
<dd>NVM Subsystem Shutdown Latency (NSSL). This field indicates the typical latency in microseconds for an NVM Subsystem Shutdown to complete.</dd> 
<dt>rsvd108</dt> 
<dd>Reserved</dd> 
<dt>plsi</dt> 
<dd>Power Loss Signaling Information (PLSI), see <i>enum nvme_id_ctrl_plsi</i></dd> 
<dt>cntrltype</dt> 
<dd>Controller Type, see <i>enum nvme_id_ctrl_cntrltype</i></dd> 
<dt>fguid</dt> 
<dd>FRU GUID, a 128-bit value that is globally unique for a given Field Replaceable Unit</dd> 
<dt>crdt1</dt> 
<dd>Controller Retry Delay time in 100 millisecond units if CQE CRD field is 1</dd> 
<dt>crdt2</dt> 
<dd>Controller Retry Delay time in 100 millisecond units if CQE CRD field is 2</dd> 
<dt>crdt3</dt> 
<dd>Controller Retry Delay time in 100 millisecond units if CQE CRD field is 3</dd> 
<dt>crcap</dt> 
<dd>Controller Reachability Capabilities (CRCAP), see <i>enum nvme_id_ctrl_crcap</i></dd> 
<dt>rsvd135</dt> 
<dd>Reserved</dd> 
<dt>nvmsr</dt> 
<dd>NVM Subsystem Report, see <i>enum nvme_id_ctrl_nvmsr</i></dd> 
<dt>vwci</dt> 
<dd>VPD Write Cycle Information, see <i>enum nvme_id_ctrl_vwci</i></dd> 
<dt>mec</dt> 
<dd>Management Endpoint Capabilities, see <i>enum nvme_id_ctrl_mec</i></dd> 
<dt>oacs</dt> 
<dd>Optional Admin Command Support,the optional Admin commands and features supported by the controller, see <i>enum nvme_id_ctrl_oacs</i>.</dd> 
<dt>acl</dt> 
<dd>Abort Command Limit, the maximum number of concurrently executing Abort commands supported by the controller. This is a 0's based value.</dd> 
<dt>aerl</dt> 
<dd>Async Event Request Limit, the maximum number of concurrently outstanding Asynchronous Event Request commands supported by the controller This is a 0's based value.</dd> 
<dt>frmw</dt> 
<dd>Firmware Updates indicates capabilities regarding firmware updates. See <i>enum nvme_id_ctrl_frmw</i>.</dd> 
<dt>lpa</dt> 
<dd>Log Page Attributes, see <i>enum nvme_id_ctrl_lpa</i>.</dd> 
<dt>elpe</dt> 
<dd>Error Log Page Entries, the maximum number of Error Information log entries that are stored by the controller. This field is a 0's based value.</dd> 
<dt>npss</dt> 
<dd>Number of Power States Supported, the number of NVM Express power states supported by the controller, indicating the number of valid entries in <i>struct nvme_id_ctrl</i>.psd. This is a 0's based value.</dd> 
<dt>avscc</dt> 
<dd>Admin Vendor Specific Command Configuration, see <i>enum nvme_id_ctrl_avscc</i>.</dd> 
<dt>apsta</dt> 
<dd>Autonomous Power State Transition Attributes, see <i>enum nvme_id_ctrl_apsta</i>.</dd> 
<dt>wctemp</dt> 
<dd>Warning Composite Temperature Threshold indicates the minimum Composite Temperature field value (see <i>struct</i> <i>nvme_smart_log</i>.critical_comp_time) that indicates an overheating condition during which controller operation continues.</dd> 
<dt>cctemp</dt> 
<dd>Critical Composite Temperature Threshold, field indicates the minimum Composite Temperature field value (see <i>struct</i> <i>nvme_smart_log</i>.critical_comp_time) that indicates a critical overheating condition.</dd> 
<dt>mtfa</dt> 
<dd>Maximum Time for Firmware Activation indicates the maximum time the controller temporarily stops processing commands to activate the firmware image, specified in 100 millisecond units. This field is always valid if the controller supports firmware activation without a reset.</dd> 
<dt>hmpre</dt> 
<dd>Host Memory Buffer Preferred Size indicates the preferred size that the host is requested to allocate for the Host Memory Buffer feature in 4 KiB units.</dd> 
<dt>hmmin</dt> 
<dd>Host Memory Buffer Minimum Size indicates the minimum size that the host is requested to allocate for the Host Memory Buffer feature in 4 KiB units.</dd> 
<dt>tnvmcap</dt> 
<dd>Total NVM Capacity, the total NVM capacity in the NVM subsystem. The value is in bytes.</dd> 
<dt>unvmcap</dt> 
<dd>Unallocated NVM Capacity, the unallocated NVM capacity in the NVM subsystem. The value is in bytes.</dd> 
<dt>rpmbs</dt> 
<dd>Replay Protected Memory Block Support, see <i>enum nvme_id_ctrl_rpmbs</i>.</dd> 
<dt>edstt</dt> 
<dd>Extended Device Self-test Time, if Device Self-test command is supported (see <i>struct nvme_id_ctrl</i>.oacs, NVME_CTRL_OACS_SELF_TEST), then this field indicates the nominal amount of time in one minute units that the controller takes to complete an extended device self-test operation when in power state 0.</dd> 
<dt>dsto</dt> 
<dd>Device Self-test Options, see <i>enum nvme_id_ctrl_dsto</i>.</dd> 
<dt>fwug</dt> 
<dd>Firmware Update Granularity indicates the granularity and alignment requirement of the firmware image being updated by the Firmware Image Download command. The value is reported in 4 KiB units. A value of 0h indicates no information on granularity is provided. A value of FFh indicates no restriction</dd> 
<dt>kas</dt> 
<dd>Keep Alive Support indicates the granularity of the Keep Alive Timer in 100 millisecond units.</dd> 
<dt>hctma</dt> 
<dd>Host Controlled Thermal Management Attributes, see <i>enum nvme_id_ctrl_hctm</i>.</dd> 
<dt>mntmt</dt> 
<dd>Minimum Thermal Management Temperature indicates the minimum temperature, in degrees Kelvin, that the host may request in the Thermal Management Temperature 1 field and Thermal Management Temperature 2 field of a Set Features command with the Feature Identifier field set to NVME_FEAT_FID_HCTM.</dd> 
<dt>mxtmt</dt> 
<dd>Maximum Thermal Management Temperature indicates the maximum temperature, in degrees Kelvin, that the host may request in the Thermal Management Temperature 1 field and Thermal Management Temperature 2 field of the Set Features command with the Feature Identifier set to NVME_FEAT_FID_HCTM.</dd> 
<dt>sanicap</dt> 
<dd>Sanitize Capabilities, see <i>enum nvme_id_ctrl_sanicap</i></dd> 
<dt>hmminds</dt> 
<dd>Host Memory Buffer Minimum Descriptor Entry Size indicates the minimum usable size of a Host Memory Buffer Descriptor Entry in 4 KiB units.</dd> 
<dt>hmmaxd</dt> 
<dd>Host Memory Maximum Descriptors Entries indicates the number of usable Host Memory Buffer Descriptor Entries.</dd> 
<dt>nsetidmax</dt> 
<dd>NVM Set Identifier Maximum, defines the maximum value of a valid NVM Set Identifier for any controller in the NVM subsystem.</dd> 
<dt>endgidmax</dt> 
<dd>Endurance Group Identifier Maximum, defines the maximum value of a valid Endurance Group Identifier for any controller in the NVM subsystem.</dd> 
<dt>anatt</dt> 
<dd>ANA Transition Time indicates the maximum amount of time, in seconds, for a transition between ANA states or the maximum amount of time, in seconds, that the controller reports the ANA change state.</dd> 
<dt>anacap</dt> 
<dd>Asymmetric Namespace Access Capabilities, see <i>enum nvme_id_ctrl_anacap</i>.</dd> 
<dt>anagrpmax</dt> 
<dd>ANA Group Identifier Maximum indicates the maximum value of a valid ANA Group Identifier for any controller in the NVM subsystem.</dd> 
<dt>nanagrpid</dt> 
<dd>Number of ANA Group Identifiers indicates the number of ANA groups supported by this controller.</dd> 
<dt>pels</dt> 
<dd>Persistent Event Log Size indicates the maximum reportable size for the Persistent Event Log.</dd> 
<dt>domainid</dt> 
<dd>Domain Identifier indicates the identifier of the domain that contains this controller.</dd> 
<dt>kpioc</dt> 
<dd>Key Per I/O Capabilities (KPIOC), see <i>enum nvme_id_ctrl_kpioc</i></dd> 
<dt>rsvd359</dt> 
<dd>Reserved</dd> 
<dt>mptfawr</dt> 
<dd>Maximum Processing Time for Firmware Activation Without Reset (MPTFAWR). This field shall indicate the estimated maximum time in 100 ms units required by the controller to process a Firmware Commit command that specifies a value of 011b in the Commit Action field</dd> 
<dt>rsvd362</dt> 
<dd>Reserved</dd> 
<dt>megcap</dt> 
<dd>Max Endurance Group Capacity indicates the maximum capacity of a single Endurance Group.</dd> 
<dt>tmpthha</dt> 
<dd>Temperature Threshold Hysteresis Attributes</dd> 
<dt>rsvd385</dt> 
<dd>Reserved</dd> 
<dt>cqt</dt> 
<dd>Command Quiesce Time (CQT). his field indicates the expected worst-case time in 1 millisecond units for the controller to quiesce all outstanding commands after a Keep Alive Timeout or other communication loss.</dd> 
<dt>rsvd388</dt> 
<dd>Reserved</dd> 
<dt>sqes</dt> 
<dd>Submission Queue Entry Size, see <i>enum nvme_id_ctrl_sqes</i>.</dd> 
<dt>cqes</dt> 
<dd>Completion Queue Entry Size, see <i>enum nvme_id_ctrl_cqes</i>.</dd> 
<dt>maxcmd</dt> 
<dd>Maximum Outstanding Commands indicates the maximum number of commands that the controller processes at one time for a particular queue.</dd> 
<dt>nn</dt> 
<dd>Number of Namespaces indicates the maximum value of a valid nsid for the NVM subsystem. If the MNAN (<i>struct nvme_id_ctrl</i>.mnan field is cleared to 0h, then this field also indicates the maximum number of namespaces supported by the NVM subsystem.</dd> 
<dt>oncs</dt> 
<dd>Optional NVM Command Support, see <i>enum nvme_id_ctrl_oncs</i>.</dd> 
<dt>fuses</dt> 
<dd>Fused Operation Support, see <i>enum nvme_id_ctrl_fuses</i>.</dd> 
<dt>fna</dt> 
<dd>Format NVM Attributes, see <i>enum nvme_id_ctrl_fna</i>.</dd> 
<dt>vwc</dt> 
<dd>Volatile Write Cache, see <i>enum nvme_id_ctrl_vwc</i>.</dd> 
<dt>awun</dt> 
<dd>Atomic Write Unit Normal indicates the size of the write operation guaranteed to be written atomically to the NVM across all namespaces with any supported namespace format during normal operation. This field is specified in logical blocks and is a 0's based value.</dd> 
<dt>awupf</dt> 
<dd>Atomic Write Unit Power Fail indicates the size of the write operation guaranteed to be written atomically to the NVM across all namespaces with any supported namespace format during a power fail or error condition. This field is specified in logical blocks and is a 0’s based value.</dd> 
<dt>icsvscc</dt> 
<dd>NVM Vendor Specific Command Configuration, see <i>enum nvme_id_ctrl_nvscc</i>.</dd> 
<dt>nwpc</dt> 
<dd>Namespace Write Protection Capabilities, see <i>enum nvme_id_ctrl_nwpc</i>.</dd> 
<dt>acwu</dt> 
<dd>Atomic Compare &amp; Write Unit indicates the size of the write operation guaranteed to be written atomically to the NVM across all namespaces with any supported namespace format for a Compare and Write fused operation. This field is specified in logical blocks and is a 0’s based value.</dd> 
<dt>ocfs</dt> 
<dd>Optional Copy Formats Supported, each bit n means controller supports Copy Format n.</dd> 
<dt>sgls</dt> 
<dd>SGL Support, see <i>enum nvme_id_ctrl_sgls</i></dd> 
<dt>mnan</dt> 
<dd>Maximum Number of Allowed Namespaces indicates the maximum number of namespaces supported by the NVM subsystem.</dd> 
<dt>maxdna</dt> 
<dd>Maximum Domain Namespace Attachments indicates the maximum of the sum of the number of namespaces attached to each I/O controller in the Domain.</dd> 
<dt>maxcna</dt> 
<dd>Maximum I/O Controller Namespace Attachments indicates the maximum number of namespaces that are allowed to be attached to this I/O controller.</dd> 
<dt>oaqd</dt> 
<dd>Optimal Aggregated Queue Depth indicates the recommended maximum total number of outstanding I/O commands across all I/O queues on the controller for optimal operation.</dd> 
<dt>rhiri</dt> 
<dd>Recommended Host-Initiated Refresh Interval (RHIRI). If the Host-Initiated Refresh capability is supported, then this field indicates the recommended time interval in days from last power down to the time at which the host should initiate the Host-Initiated Refresh operation. If this field is cleared to 0h, then this field is not reported.</dd> 
<dt>hirt</dt> 
<dd>Host-Initiated Refresh Time (HIRT). If the Host-Initiated Refresh capability is supported, then this field indicates the nominal amount of time in minutes that the controller takes to complete the Host-Initiated Refresh operation. If this field is cleared to 0h, then this field is not reported.</dd> 
<dt>cmmrtd</dt> 
<dd>Controller Maximum Memory Range Tracking Descriptors indicates the maximum number of Memory Range Tracking Descriptors the controller supports.</dd> 
<dt>nmmrtd</dt> 
<dd>NVM Subsystem Maximum Memory Range Tracking Descriptors indicates the maximum number of Memory Range Tracking Descriptors the NVM subsystem supports.</dd> 
<dt>minmrtg</dt> 
<dd>Minimum Memory Range Tracking Granularity indicates the minimum value supported in the Requested Memory Range Tracking Granularity (RMRTG) field of the Track Memory Ranges data structure.</dd> 
<dt>maxmrtg</dt> 
<dd>Maximum Memory Range Tracking Granularity indicates the maximum value supported in the Requested Memory Range Tracking Granularity (RMRTG) field of the Track Memory Ranges data structure.</dd> 
<dt>trattr</dt> 
<dd>Tracking Attributes indicates supported attributes for the Track Send command and Track Receive command. see <i>enum nvme_id_ctrl_trattr</i></dd> 
<dt>rsvd577</dt> 
<dd>Reserved</dd> 
<dt>mcudmq</dt> 
<dd>Maximum Controller User Data Migration Queues indicates the maximum number of User Data Migration Queues supported by the controller.</dd> 
<dt>mnsudmq</dt> 
<dd>Maximum NVM Subsystem User Data Migration Queues indicates the maximum number of User Data Migration Queues supported by the NVM subsystem.</dd> 
<dt>mcmr</dt> 
<dd>Maximum CDQ Memory Ranges indicates the maximum number of memory ranges allowed to be specified by the PRP1 field of a Controller Data Queue command.</dd> 
<dt>nmcmr</dt> 
<dd>NVM Subsystem Maximum CDQ Memory Ranges indicates the maximum number of memory ranges for all Controller Data Queues in the NVM subsystem.</dd> 
<dt>mcdqpc</dt> 
<dd>Maximum Controller Data Queue PRP Count indicates the maximum number of PRPs allowed to be specified in the PRP list in the Controller Data Queue command.</dd> 
<dt>rsvd588</dt> 
<dd>Reserved</dd> 
<dt>subnqn</dt> 
<dd>NVM Subsystem NVMe Qualified Name, UTF-8 null terminated string</dd> 
<dt>rsvd1024</dt> 
<dd>Reserved</dd> 
<dt>ioccsz</dt> 
<dd>I/O Queue Command Capsule Supported Size, defines the maximum I/O command capsule size in 16 byte units.</dd> 
<dt>iorcsz</dt> 
<dd>I/O Queue Response Capsule Supported Size, defines the maximum I/O response capsule size in 16 byte units.</dd> 
<dt>icdoff</dt> 
<dd>In Capsule Data Offset, defines the offset where data starts within a capsule. This value is applicable to I/O Queues only.</dd> 
<dt>fcatt</dt> 
<dd>Fabrics Controller Attributes, see <i>enum nvme_id_ctrl_fcatt</i>.</dd> 
<dt>msdbd</dt> 
<dd>Maximum SGL Data Block Descriptors indicates the maximum number of SGL Data Block or Keyed SGL Data Block descriptors that a host is allowed to place in a capsule. A value of 0h indicates no limit.</dd> 
<dt>ofcs</dt> 
<dd>Optional Fabric Commands Support, see <i>enum nvme_id_ctrl_ofcs</i>.</dd> 
<dt>dctype</dt> 
<dd>Discovery Controller Type (DCTYPE). This field indicates what type of Discovery controller the controller is (see enum nvme_id_ctrl_dctype)</dd> 
<dt>rsvd1807</dt> 
<dd>Reserved</dd> 
<dt>psd</dt> 
<dd>Power State Descriptors, see <i>struct nvme_id_psd</i>.</dd> 
<dt>vs</dt> 
<dd>Vendor Specific</dd>
</dl>
