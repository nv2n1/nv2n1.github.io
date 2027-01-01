---
title: "nvme_endurance_group_log(2)"
name: "nvme_endurance_group_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_endurance_group_log/"
description: "struct nvme_endurance_group_log – Endurance Group Information Log"
---

<p>struct nvme_endurance_group_log – Endurance Group Information Log</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_endurance_group_log {
__u8 critical_warning;
__u8 endurance_group_features;
__u8 rsvd2;
__u8 avl_spare;
__u8 avl_spare_threshold;
__u8 percent_used;
__le16 domain_identifier;
__u8 rsvd8[24];
__u8 endurance_estimate[16];
__u8 data_units_read[16];
__u8 data_units_written[16];
__u8 media_units_written[16];
__u8 host_read_cmds[16];
__u8 host_write_cmds[16];
__u8 media_data_integrity_err[16];
__u8 num_err_info_log_entries[16];
__u8 total_end_grp_cap[16];
__u8 unalloc_end_grp_cap[16];
__u8 rsvd192[320];
};</code></pre><h2>Members</h2>
<dl> 
<dt>critical_warning</dt> 
<dd>Critical Warning</dd> 
<dt>endurance_group_features</dt> 
<dd>Endurance Group Features</dd> 
<dt>rsvd2</dt> 
<dd>Reserved</dd> 
<dt>avl_spare</dt> 
<dd>Available Spare</dd> 
<dt>avl_spare_threshold</dt> 
<dd>Available Spare Threshold</dd> 
<dt>percent_used</dt> 
<dd>Percentage Used</dd> 
<dt>domain_identifier</dt> 
<dd>Domain Identifier</dd> 
<dt>rsvd8</dt> 
<dd>Reserved</dd> 
<dt>endurance_estimate</dt> 
<dd>Endurance Estimate</dd> 
<dt>data_units_read</dt> 
<dd>Data Units Read</dd> 
<dt>data_units_written</dt> 
<dd>Data Units Written</dd> 
<dt>media_units_written</dt> 
<dd>Media Units Written</dd> 
<dt>host_read_cmds</dt> 
<dd>Host Read Commands</dd> 
<dt>host_write_cmds</dt> 
<dd>Host Write Commands</dd> 
<dt>media_data_integrity_err</dt> 
<dd>Media and Data Integrity Errors</dd> 
<dt>num_err_info_log_entries</dt> 
<dd>Number of Error Information Log Entries</dd> 
<dt>total_end_grp_cap</dt> 
<dd>Total Endurance Group Capacity</dd> 
<dt>unalloc_end_grp_cap</dt> 
<dd>Unallocated Endurance Group Capacity</dd> 
<dt>rsvd192</dt> 
<dd>Reserved</dd>
</dl>
