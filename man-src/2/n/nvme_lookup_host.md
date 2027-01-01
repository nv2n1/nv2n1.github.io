---
title: "nvme_lookup_host(2)"
name: "nvme_lookup_host"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lookup_host/"
description: "nvme_lookup_host – Lookup nvme_host_t object"
---

<p>nvme_lookup_host – Lookup nvme_host_t object</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_host_t nvme_lookup_host (nvme_root_t r , const char *hostnqn , const char *hostid );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>r</dt> 
<dd><i>nvme_root_t</i> object</dd> 
<dt>hostnqn</dt> 
<dd>Host NQN</dd> 
<dt>hostid</dt> 
<dd>Host ID</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Lookup a nvme_host_t object based on <i>hostnqn</i> and <i>hostid</i> or create one if not found.</p> <h2>RETURN</h2>
<p><i>nvme_host_t</i> object</p>
