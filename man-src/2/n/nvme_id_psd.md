---
title: "nvme_id_psd(2)"
name: "nvme_id_psd"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_psd/"
description: "struct nvme_id_psd – Power Management data structure"
---

<p>struct nvme_id_psd – Power Management data structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_id_psd {
__le16 mp;
__u8 rsvd2;
__u8 flags;
__le32 enlat;
__le32 exlat;
__u8 rrt;
__u8 rrl;
__u8 rwt;
__u8 rwl;
__le16 idlp;
__u8 ips;
__u8 rsvd19;
__le16 actp;
__u8 apws;
__u8 epfrt;
__u8 fqvt;
__u8 epfvt;
__u8 epfr_fqv_ts;
__u8 epfvts;
__u8 rsvd28[4];
};</code></pre><h2>Members</h2>
<dl> 
<dt>mp</dt> 
<dd>Maximum Power indicates the sustained maximum power consumed by the NVM subsystem in this power state. The power in Watts is equal to the value in this field multiplied by the scale specified in the Max Power Scale bit (see <i>enum nvme_psd_flags</i>). A value of 0 indicates Maximum Power is not reported.</dd> 
<dt>rsvd2</dt> 
<dd>Reserved</dd> 
<dt>flags</dt> 
<dd>Additional decoding flags, see <i>enum nvme_psd_flags</i>.</dd> 
<dt>enlat</dt> 
<dd>Entry Latency indicates the maximum latency in microseconds associated with entering this power state. A value of 0 indicates Entry Latency is not reported.</dd> 
<dt>exlat</dt> 
<dd>Exit Latency indicates the maximum latency in microseconds associated with exiting this power state. A value of 0 indicates Exit Latency is not reported.</dd> 
<dt>rrt</dt> 
<dd>Relative Read Throughput indicates the read throughput rank associated with this power state relative to others. The value in this is less than the number of supported power states.</dd> 
<dt>rrl</dt> 
<dd>Relative Read Latency indicates the read latency rank associated with this power state relative to others. The value in this field is less than the number of supported power states.</dd> 
<dt>rwt</dt> 
<dd>Relative Write Throughput indicates write throughput rank associated with this power state relative to others. The value in this field is less than the number of supported power states</dd> 
<dt>rwl</dt> 
<dd>Relative Write Latency indicates the write latency rank associated with this power state relative to others. The value in this field is less than the number of supported power states</dd> 
<dt>idlp</dt> 
<dd>Idle Power indicates the typical power consumed by the NVM subsystem over 30 seconds in this power state when idle.</dd> 
<dt>ips</dt> 
<dd>Idle Power Scale indicates the scale for <i>struct nvme_id_psd</i>.idlp, see <i>enum nvme_psd_ps</i> for decoding this field.</dd> 
<dt>rsvd19</dt> 
<dd>Reserved</dd> 
<dt>actp</dt> 
<dd>Active Power indicates the largest average power consumed by the NVM subsystem over a 10 second period in this power state with the workload indicated in the Active Power Workload field.</dd> 
<dt>apws</dt> 
<dd>Bits 7-6: Active Power Scale(APS) indicates the scale for the <i>struct</i> <i>nvme_id_psd</i>.actp, see <i>enum nvme_psd_ps</i> for decoding this value. Bits 2-0: Active Power Workload(APW) indicates the workload used to calculate maximum power for this power state. See <i>enum nvme_psd_workload</i> for decoding this field.</dd> 
<dt>epfrt</dt> 
<dd>Emergency power fail recovery time</dd> 
<dt>fqvt</dt> 
<dd>Forced quiescence vault time</dd> 
<dt>epfvt</dt> 
<dd>Emergency power fail vault time</dd> 
<dt>epfr_fqv_ts</dt> 
<dd>Bits 7-4: Forced quiescence vault time scale Bits 3-0: Emergency power fail recovery time scale</dd> 
<dt>epfvts</dt> 
<dd>Bits 3-0: Emergency power fail vault time scale</dd> 
<dt>rsvd28</dt> 
<dd>Reserved</dd>
</dl>
