---
title: "nvme_mi_set_probe_enabled(2)"
name: "nvme_mi_set_probe_enabled"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_set_probe_enabled/"
description: "nvme_mi_set_probe_enabled – enable/disable the probe for new endpoints"
---

<p>nvme_mi_set_probe_enabled – enable/disable the probe for new endpoints</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_mi_set_probe_enabled (nvme_root_t root , bool enabled );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>root</dt> 
<dd><i>nvme_root_t</i> object</dd> 
<dt>enabled</dt> 
<dd>whether to probe new endpoints</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Controls whether newly-created endpoints are probed for quirks on creation. Defaults to enabled, which results in some initial messaging with the endpoint to determine model-specific details.</p>
