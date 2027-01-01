---
title: "nvme_ns_identify_descs(2)"
name: "nvme_ns_identify_descs"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_identify_descs/"
description: "nvme_ns_identify_descs – Issue an 'identify descriptors' command"
---

<p>nvme_ns_identify_descs – Issue an 'identify descriptors' command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_ns_identify_descs (nvme_ns_t n , struct nvme_ns_id_desc *descs );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>n</dt> 
<dd>Namespace instance</dd> 
<dt>descs</dt> 
<dd>List of identify descriptors</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Writes the data returned by the 'identify descriptors' command into <i>descs</i>.</p> <h2>RETURN</h2>
<p>0 on success, -1 on error.</p>
