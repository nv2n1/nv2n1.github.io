---
title: "nvme_telemetry_log(2)"
name: "nvme_telemetry_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_telemetry_log/"
description: "struct nvme_telemetry_log – Retrieve internal data specific to the manufacturer."
---

<p>struct nvme_telemetry_log – Retrieve internal data specific to the manufacturer.</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_telemetry_log {
__u8 lpi;
__u8 rsvd1[4];
__u8 ieee[3];
__le16 dalb1;
__le16 dalb2;
__le16 dalb3;
__u8 rsvd14[2];
__le32 dalb4;
__u8 rsvd20[360];
__u8 ths;
union {
__u8 hostdgn;
__u8 tcs;
};
__u8 ctrlavail;
__u8 ctrldgn;
__u8 rsnident[128];
__u8 data_area[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>lpi</dt> 
<dd>Log Identifier, either NVME_LOG_LID_TELEMETRY_HOST or NVME_LOG_LID_TELEMETRY_CTRL</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd> 
<dt>ieee</dt> 
<dd>IEEE OUI Identifier is the Organization Unique Identifier (OUI) for the controller vendor that is able to interpret the data.</dd> 
<dt>dalb1</dt> 
<dd>Telemetry Host/Controller Initiated Data Area 1 Last Block is the value of the last block in this area.</dd> 
<dt>dalb2</dt> 
<dd>Telemetry Host/Controller Initiated Data Area 1 Last Block is the value of the last block in this area.</dd> 
<dt>dalb3</dt> 
<dd>Telemetry Host/ControllerInitiated Data Area 1 Last Block is the value of the last block in this area.</dd> 
<dt>rsvd14</dt> 
<dd>Reserved</dd> 
<dt>dalb4</dt> 
<dd>Telemetry Host/Controller Initiated Data Area 4 Last Block is the value of the last block in this area.</dd> 
<dt>rsvd20</dt> 
<dd>Reserved</dd> 
<dt>ths</dt> 
<dd>Telemetry Host-Initiated Scope</dd> 
<dt>{unnamed_union}</dt> 
<dd>anonymous</dd> 
<dt>hostdgn</dt> 
<dd>Telemetry Host-Initiated Data Generation Number is a value that is incremented each time the host initiates a capture of its internal controller state in the controller.</dd> 
<dt>tcs</dt> 
<dd>Telemetry Controller-Initiated Scope</dd> 
<dt>ctrlavail</dt> 
<dd>Telemetry Controller-Initiated Data Available, if cleared, then the controller telemetry log does not contain saved internal controller state. If this field is set to 1h, the controller log contains saved internal controller state. If this field is set to 1h, the data will be latched until the host releases it by reading the log with RAE cleared.</dd> 
<dt>ctrldgn</dt> 
<dd>Telemetry Controller-Initiated Data Generation Number is a value that is incremented each time the controller initiates a capture of its internal controller state in the controller .</dd> 
<dt>rsnident</dt> 
<dd>Reason Identifiers a vendor specific identifier that describes the operating conditions of the controller at the time of capture.</dd> 
<dt>data_area</dt> 
<dd>Telemetry data blocks, vendor specific information data.</dd>
</dl> <h2>Description</h2>
<p>This log consists of a header describing the log and zero or more Telemetry Data Blocks. All Telemetry Data Blocks are NVME_LOG_TELEM_BLOCK_SIZE, 512 bytes, in size. This log captures the controller’s internal state.</p>
