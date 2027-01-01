---
title: "nvme_mi_mi_read_mi_data_port(2)"
name: "nvme_mi_mi_read_mi_data_port"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_mi_read_mi_data_port/"
description: "nvme_mi_mi_read_mi_data_port – Perform a Read MI Data Structure command, retrieving port data."
---

<p>nvme_mi_mi_read_mi_data_port – Perform a Read MI Data Structure command, retrieving port data.</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_mi_read_mi_data_port (nvme_mi_ep_t ep , __u8 portid , struct nvme_mi_read_port_info *p );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ep</dt> 
<dd>endpoint for MI communication</dd> 
<dt>portid</dt> 
<dd>id of port data to retrieve</dd> 
<dt>p</dt> 
<dd>port information to populate</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieves the Port information, for the specified port ID. The subsystem data (from <i>nvme_mi_mi_read_mi_data_subsys</i>) nmp field contains the allowed range of port IDs.</p>
<p>See <i>struct nvme_mi_read_port_info</i>.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise..</p>
