---
title: "nvme_ns_identify(2)"
name: "nvme_ns_identify"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_identify/"
description: "nvme_ns_identify – Issue an 'identify namespace' command"
---

<p>nvme_ns_identify – Issue an 'identify namespace' command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_ns_identify (nvme_ns_t n , struct nvme_id_ns *ns );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>n</dt> 
<dd>Namespace instance</dd> 
<dt>ns</dt> 
<dd><i>nvme_id_ns</i> buffer</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Writes the data returned by the 'identify namespace' command into <i>ns</i>.</p> <h2>RETURN</h2>
<p>0 on success, -1 on error.</p>
