---
title: "nvme_io_opcode(2)"
name: "nvme_io_opcode"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_io_opcode/"
description: "enum nvme_io_opcode – Opcodes for I/O Commands"
---

<p>enum nvme_io_opcode – Opcodes for I/O Commands</p> <h2>SYNOPSIS</h2>
<p>enum nvme_io_opcode { nvme_cmd_flush , nvme_cmd_write , nvme_cmd_read , nvme_cmd_write_uncor , nvme_cmd_compare , nvme_cmd_write_zeroes , nvme_cmd_dsm , nvme_cmd_verify , nvme_cmd_resv_register , nvme_cmd_resv_report , nvme_cmd_resv_acquire , nvme_cmd_io_mgmt_recv , nvme_cmd_resv_release , nvme_cmd_cancel , nvme_cmd_copy , nvme_cmd_io_mgmt_send , nvme_zns_cmd_mgmt_send , nvme_zns_cmd_mgmt_recv , nvme_zns_cmd_append , nvme_cmd_fabric</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>nvme_cmd_flush</dt> 
<dd>Flush</dd> 
<dt>nvme_cmd_write</dt> 
<dd>Write</dd> 
<dt>nvme_cmd_read</dt> 
<dd>Read</dd> 
<dt>nvme_cmd_write_uncor</dt> 
<dd>Write Uncorrectable</dd> 
<dt>nvme_cmd_compare</dt> 
<dd>Compare</dd> 
<dt>nvme_cmd_write_zeroes</dt> 
<dd>write Zeros</dd> 
<dt>nvme_cmd_dsm</dt> 
<dd>Dataset Management</dd> 
<dt>nvme_cmd_verify</dt> 
<dd>Verify</dd> 
<dt>nvme_cmd_resv_register</dt> 
<dd>Reservation Register</dd> 
<dt>nvme_cmd_resv_report</dt> 
<dd>Reservation Report</dd> 
<dt>nvme_cmd_resv_acquire</dt> 
<dd>Reservation Acquire</dd> 
<dt>nvme_cmd_io_mgmt_recv</dt> 
<dd>I/O Management Receive</dd> 
<dt>nvme_cmd_resv_release</dt> 
<dd>Reservation Release</dd> 
<dt>nvme_cmd_cancel</dt> 
<dd>Cancel</dd> 
<dt>nvme_cmd_copy</dt> 
<dd>Copy</dd> 
<dt>nvme_cmd_io_mgmt_send</dt> 
<dd>I/O Management Send</dd> 
<dt>nvme_zns_cmd_mgmt_send</dt> 
<dd>Zone Management Send</dd> 
<dt>nvme_zns_cmd_mgmt_recv</dt> 
<dd>Zone Management Receive</dd> 
<dt>nvme_zns_cmd_append</dt> 
<dd>Zone Append</dd> 
<dt>nvme_cmd_fabric</dt> 
<dd>Fabric Commands</dd>
</dl>
