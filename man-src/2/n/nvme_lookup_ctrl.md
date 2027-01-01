---
title: "nvme_lookup_ctrl(2)"
name: "nvme_lookup_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lookup_ctrl/"
description: "nvme_lookup_ctrl – Lookup nvme_ctrl_t object"
---

<p>nvme_lookup_ctrl – Lookup nvme_ctrl_t object</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_ctrl_t nvme_lookup_ctrl (nvme_subsystem_t s , const char *transport , const char *traddr , const char *host_traddr , const char *host_iface , const char *trsvcid , nvme_ctrl_t p );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>s</dt> 
<dd><i>nvme_subsystem_t</i> object</dd> 
<dt>transport</dt> 
<dd>Transport name</dd> 
<dt>traddr</dt> 
<dd>Transport address</dd> 
<dt>host_traddr</dt> 
<dd>Host transport address</dd> 
<dt>host_iface</dt> 
<dd>Host interface name</dd> 
<dt>trsvcid</dt> 
<dd>Transport service identifier</dd> 
<dt>p</dt> 
<dd>Previous controller instance</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Lookup a controller in <i>s</i> based on <i>transport</i>, <i>traddr</i>, <i>host_traddr</i>, <i>host_iface</i>, and <i>trsvcid</i>. <i>transport</i> must be specified, other fields may be required depending on the transport. A new object is created if none is found. If <i>p</i> is specified the lookup will start at <i>p</i> instead of the first controller.</p> <h2>RETURN</h2>
<p>Controller instance</p>
