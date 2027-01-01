---
title: "nvme_phy_rx_eom_log(2)"
name: "nvme_phy_rx_eom_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_phy_rx_eom_log/"
description: "struct nvme_phy_rx_eom_log – Physical Interface Receiver Eye Opening Measurement Log"
---

<p>struct nvme_phy_rx_eom_log – Physical Interface Receiver Eye Opening Measurement Log</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_phy_rx_eom_log {
__u8 lid;
__u8 eomip;
__le16 hsize;
__le32 rsize;
__u8 eomdgn;
__u8 lr;
__u8 odp;
__u8 lanes;
__u8 epl;
__u8 lspfc;
__u8 li;
__u8 rsvd15[3];
__le16 lsic;
__le32 dsize;
__le16 nd;
__le16 maxtb;
__le16 maxlr;
__le16 etgood;
__le16 etbetter;
__le16 etbest;
__u8 rsvd36[28];
struct nvme_eom_lane_desc descs[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>lid</dt> 
<dd>Log Identifier</dd> 
<dt>eomip</dt> 
<dd>EOM In Progress</dd> 
<dt>hsize</dt> 
<dd>Header Size</dd> 
<dt>rsize</dt> 
<dd>Result Size</dd> 
<dt>eomdgn</dt> 
<dd>EOM Data Generation Number</dd> 
<dt>lr</dt> 
<dd>Log Revision</dd> 
<dt>odp</dt> 
<dd>Optional Data Present</dd> 
<dt>lanes</dt> 
<dd>Number of lanes configured for this port</dd> 
<dt>epl</dt> 
<dd>Eyes Per Lane</dd> 
<dt>lspfc</dt> 
<dd>Log Specific Parameter Field Copy</dd> 
<dt>li</dt> 
<dd>Link Information</dd> 
<dt>rsvd15</dt> 
<dd>Reserved</dd> 
<dt>lsic</dt> 
<dd>Log Specific Identifier Copy</dd> 
<dt>dsize</dt> 
<dd>Descriptor Size</dd> 
<dt>nd</dt> 
<dd>Number of Descriptors</dd> 
<dt>maxtb</dt> 
<dd>Maximum Top Bottom</dd> 
<dt>maxlr</dt> 
<dd>Maximum Left Right</dd> 
<dt>etgood</dt> 
<dd>Estimated Time for Good Quality</dd> 
<dt>etbetter</dt> 
<dd>Estimated Time for Better Quality</dd> 
<dt>etbest</dt> 
<dd>Estimated Time for Best Quality</dd> 
<dt>rsvd36</dt> 
<dd>Reserved</dd> 
<dt>descs</dt> 
<dd>EOM Lane Descriptors</dd>
</dl>
