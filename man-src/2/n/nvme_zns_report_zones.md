---
title: "nvme_zns_report_zones(2)"
name: "nvme_zns_report_zones"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_zns_report_zones/"
description: "nvme_zns_report_zones – Return the list of zones"
---

<p>nvme_zns_report_zones – Return the list of zones</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_zns_report_zones (int fd , __u32 nsid , __u64 slba , enum nvme_zns_report_options opts , bool extended , bool partial , __u32 data_len , void *data , __u32 timeout , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace ID</dd> 
<dt>slba</dt> 
<dd>Starting LBA</dd> 
<dt>opts</dt> 
<dd>Reporting options</dd> 
<dt>extended</dt> 
<dd>Extended report</dd> 
<dt>partial</dt> 
<dd>Partial report requested</dd> 
<dt>data_len</dt> 
<dd>Length of the data buffer</dd> 
<dt>data</dt> 
<dd>Userspace address of the report zones data</dd> 
<dt>timeout</dt> 
<dd>timeout in ms</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
