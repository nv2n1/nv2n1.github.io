---
title: "nvmf_hostnqn_generate_from_hostid(2)"
name: "nvmf_hostnqn_generate_from_hostid"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_hostnqn_generate_from_hostid/"
description: "nvmf_hostnqn_generate_from_hostid – Generate a host nqn from host identifier"
---

<p>nvmf_hostnqn_generate_from_hostid – Generate a host nqn from host identifier</p> <h2>SYNOPSIS</h2>
<pre><code>char * nvmf_hostnqn_generate_from_hostid (char *hostid );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>hostid</dt> 
<dd>Host identifier</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If <i>hostid</i> is NULL, the function generates it based on the machine identifier.</p> <h2>RETURN</h2>
<p>On success, an NVMe Qualified Name for host identification. This name is based on the given host identifier. On failure, NULL.</p>
