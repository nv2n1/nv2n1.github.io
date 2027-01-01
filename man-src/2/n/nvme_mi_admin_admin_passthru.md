---
title: "nvme_mi_admin_admin_passthru(2)"
name: "nvme_mi_admin_admin_passthru"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_admin_passthru/"
description: "nvme_mi_admin_admin_passthru – Submit an nvme admin passthrough command"
---

<p>nvme_mi_admin_admin_passthru – Submit an nvme admin passthrough command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_admin_passthru (nvme_mi_ctrl_t ctrl , __u8 opcode , __u8 flags , __u16 rsvd , __u32 nsid , __u32 cdw2 , __u32 cdw3 , __u32 cdw10 , __u32 cdw11 , __u32 cdw12 , __u32 cdw13 , __u32 cdw14 , __u32 cdw15 , __u32 data_len , void *data , __u32 metadata_len , void *metadata , __u32 timeout_ms , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to send command to</dd> 
<dt>opcode</dt> 
<dd>The nvme admin command to send</dd> 
<dt>flags</dt> 
<dd>NVMe command flags (not used)</dd> 
<dt>rsvd</dt> 
<dd>Reserved for future use</dd> 
<dt>nsid</dt> 
<dd>Namespace identifier</dd> 
<dt>cdw2</dt> 
<dd>Command dword 2</dd> 
<dt>cdw3</dt> 
<dd>Command dword 3</dd> 
<dt>cdw10</dt> 
<dd>Command dword 10</dd> 
<dt>cdw11</dt> 
<dd>Command dword 11</dd> 
<dt>cdw12</dt> 
<dd>Command dword 12</dd> 
<dt>cdw13</dt> 
<dd>Command dword 13</dd> 
<dt>cdw14</dt> 
<dd>Command dword 14</dd> 
<dt>cdw15</dt> 
<dd>Command dword 15</dd> 
<dt>data_len</dt> 
<dd>Length of the data transferred in this command in bytes</dd> 
<dt>data</dt> 
<dd>Pointer to user address of the data buffer</dd> 
<dt>metadata_len</dt> 
<dd>Length of metadata transferred in this command(not used)</dd> 
<dt>metadata</dt> 
<dd>Pointer to user address of the metadata buffer(not used)</dd> 
<dt>timeout_ms</dt> 
<dd>How long to wait for the command to complete</dd> 
<dt>result</dt> 
<dd>Optional field to return the result from the CQE dword 0</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Send a customized NVMe Admin command request message and get the corresponding response message.</p>
<p>This interface supports no data, host to controller and controller to host but it doesn't support bidirectional data transfer. Also this interface only supports data transfer size range [0, 4096] (bytes) so the &amp; data_len parameter must be less than 4097.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
