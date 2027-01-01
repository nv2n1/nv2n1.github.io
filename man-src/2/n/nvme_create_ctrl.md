---
title: "nvme_create_ctrl(2)"
name: "nvme_create_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_create_ctrl/"
description: "nvme_create_ctrl – Allocate an unconnected NVMe controller"
---

<p>nvme_create_ctrl – Allocate an unconnected NVMe controller</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_ctrl_t nvme_create_ctrl (nvme_root_t r , const char *subsysnqn , const char *transport , const char *traddr , const char *host_traddr , const char *host_iface , const char *trsvcid );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>r</dt> 
<dd>NVMe root element</dd> 
<dt>subsysnqn</dt> 
<dd>Subsystem NQN</dd> 
<dt>transport</dt> 
<dd>Transport type</dd> 
<dt>traddr</dt> 
<dd>Transport address</dd> 
<dt>host_traddr</dt> 
<dd>Host transport address</dd> 
<dt>host_iface</dt> 
<dd>Host interface name</dd> 
<dt>trsvcid</dt> 
<dd>Transport service ID</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Creates an unconnected controller to be used for <b>nvme_add_ctrl</b>.</p> <h2>RETURN</h2>
<p>Controller instance</p>
