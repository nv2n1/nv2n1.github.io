---
title: "nvmf_get_discovery_log(2)"
name: "nvmf_get_discovery_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_get_discovery_log/"
description: "nvmf_get_discovery_log – Return the discovery log page"
---

<p>nvmf_get_discovery_log – Return the discovery log page</p> <h2>SYNOPSIS</h2>
<pre><code>int nvmf_get_discovery_log (nvme_ctrl_t c , struct nvmf_discovery_log **logp , int max_retries );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Discovery controller to use</dd> 
<dt>logp</dt> 
<dd>Pointer to the log page to be returned</dd> 
<dt>max_retries</dt> 
<dd>Number of retries in case of failure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The memory allocated for the log page and returned in <i>logp</i> must be freed by the caller using <b>free</b>.</p> <h2>NOTE</h2>
<p>Consider using <b>nvmf_get_discovery_wargs</b> instead.</p> <h2>RETURN</h2>
<p>0 on success; on failure -1 is returned and errno is set</p>
