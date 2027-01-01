---
title: "nvme_lookup_subsystem(2)"
name: "nvme_lookup_subsystem"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lookup_subsystem/"
description: "nvme_lookup_subsystem – Lookup nvme_subsystem_t object"
---

<p>nvme_lookup_subsystem – Lookup nvme_subsystem_t object</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_subsystem_t nvme_lookup_subsystem (struct nvme_host *h , const char *name , const char *subsysnqn );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>h</dt> 
<dd><i>nvme_host_t</i> object</dd> 
<dt>name</dt> 
<dd>Name of the subsystem (may be NULL)</dd> 
<dt>subsysnqn</dt> 
<dd>Subsystem NQN</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Lookup a <i>nvme_subsystem_t</i> object in <i>h</i> base on <i>name</i> (if present) and <i>subsysnqn</i> or create one if not found.</p> <h2>RETURN</h2>
<p>nvme_subsystem_t object</p>
