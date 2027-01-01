---
title: "nvme_identify_iocs_ns_csi_user_data_format(2)"
name: "nvme_identify_iocs_ns_csi_user_data_format"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify_iocs_ns_csi_user_data_format/"
description: "nvme_identify_iocs_ns_csi_user_data_format – Identify I/O command set namespace data structure"
---

<p>nvme_identify_iocs_ns_csi_user_data_format – Identify I/O command set namespace data structure</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_identify_iocs_ns_csi_user_data_format (int fd , __u16 user_data_format , __u8 uuidx , enum nvme_csi csi , void *data );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>user_data_format</dt> 
<dd>Return namespaces capability of identifier</dd> 
<dt>uuidx</dt> 
<dd>UUID selection, if supported</dd> 
<dt>csi</dt> 
<dd>Command Set Identifier</dd> 
<dt>data</dt> 
<dd>User space destination address to transfer the data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>I/O Command Set specific Identify Namespace data structure for the specified User Data Format index containing the namespace capabilities for the I/O Command Set specified in the CSI field.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
