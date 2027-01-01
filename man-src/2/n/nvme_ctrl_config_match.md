---
title: "nvme_ctrl_config_match(2)"
name: "nvme_ctrl_config_match"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_config_match/"
description: "nvme_ctrl_config_match – Check if ctrl @c matches config params"
---

<p>nvme_ctrl_config_match – Check if ctrl @c matches config params</p> <h2>SYNOPSIS</h2>
<pre><code>bool nvme_ctrl_config_match (struct nvme_ctrl *c , const char *transport , const char *traddr , const char *trsvcid , const char *subsysnqn , const char *host_traddr , const char *host_iface );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>An existing controller instance</dd> 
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
<p>Check that controller <i>c</i> matches parameters: <i>transport</i>, <i>traddr</i>, <i>trsvcid</i>, <i>subsysnqn</i>, <i>host_traddr</i>, and <i>host_iface</i>. Parameters set to NULL will be ignored.</p> <h2>RETURN</h2>
<p>true if there's a match, false otherwise.</p>
