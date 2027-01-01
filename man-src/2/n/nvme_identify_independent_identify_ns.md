---
title: "nvme_identify_independent_identify_ns(2)"
name: "nvme_identify_independent_identify_ns"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify_independent_identify_ns/"
description: "nvme_identify_independent_identify_ns – I/O command set independent Identify namespace data"
---

<p>nvme_identify_independent_identify_ns – I/O command set independent Identify namespace data</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_identify_independent_identify_ns (int fd , __u32 nsid , struct nvme_id_independent_id_ns *ns );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Return namespaces greater than this identifier</dd> 
<dt>ns</dt> 
<dd>I/O Command Set Independent Identify Namespace data structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The I/O command set independent Identify namespace data structure for the namespace identified with <i>ns</i> is returned to the host.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
