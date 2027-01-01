---
title: "nvme_subsystem_lookup_namespace(2)"
name: "nvme_subsystem_lookup_namespace"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_subsystem_lookup_namespace/"
description: "nvme_subsystem_lookup_namespace – lookup namespace by NSID"
---

<p>nvme_subsystem_lookup_namespace – lookup namespace by NSID</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_ns_t nvme_subsystem_lookup_namespace (struct nvme_subsystem *s , __u32 nsid );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>s</dt> 
<dd>nvme_subsystem_t object</dd> 
<dt>nsid</dt> 
<dd>Namespace id</dd>
</dl> <h2>RETURN</h2>
<p>nvme_ns_t of the namespace with id <i>nsid</i> in subsystem <i>s</i></p>
