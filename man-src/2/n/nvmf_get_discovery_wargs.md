---
title: "nvmf_get_discovery_wargs(2)"
name: "nvmf_get_discovery_wargs"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_get_discovery_wargs/"
description: "nvmf_get_discovery_wargs – Get the discovery log page with args"
---

<p>nvmf_get_discovery_wargs – Get the discovery log page with args</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvmf_discovery_log * nvmf_get_discovery_wargs (struct nvme_get_discovery_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd>Argument structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function is similar to <b>nvmf_get_discovery_log</b>, but takes an extensible <i>args</i> parameter. <i>args</i> provides more options than <b>nvmf_get_discovery_log</b>.</p>
<p>This function performs a get discovery log page (DLP) command and returns the DLP. The memory allocated for the returned DLP must be freed by the caller using <b>free</b>.</p> <h2>RETURN</h2>
<p>Pointer to the discovery log page (to be freed). NULL on failure and errno is set.</p>
