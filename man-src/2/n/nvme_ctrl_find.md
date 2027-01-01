---
title: "nvme_ctrl_find(2)"
name: "nvme_ctrl_find"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_find/"
description: "nvme_ctrl_find – Locate an existing controller"
---

<p>nvme_ctrl_find – Locate an existing controller</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_ctrl_t nvme_ctrl_find (nvme_subsystem_t s , const char *transport , const char *traddr , const char *trsvcid , const char *subsysnqn , const char *host_traddr , const char *host_iface );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>s</dt> 
<dd><i>nvme_subsystem_t</i> object</dd> 
<dt>transport</dt> 
<dd>Transport name</dd> 
<dt>traddr</dt> 
<dd>Transport address</dd> 
<dt>trsvcid</dt> 
<dd>Transport service identifier</dd> 
<dt>subsysnqn</dt> 
<dd>Subsystem NQN</dd> 
<dt>host_traddr</dt> 
<dd>Host transport address</dd> 
<dt>host_iface</dt> 
<dd>Host interface name</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Lookup a controller in <i>s</i> based on <i>transport</i>, <i>traddr</i>, <i>trsvcid</i>, <i>subsysnqn</i>, <i>host_traddr</i>, and <i>host_iface</i>. <i>transport</i> must be specified, other fields may be required depending on the transport. Parameters set to NULL will be ignored.</p>
<p>Unlike <b>nvme_lookup_ctrl</b>, this function does not create a new object if an existing controller cannot be found.</p> <h2>RETURN</h2>
<p>Controller instance on success, NULL otherwise.</p>
