---
title: "nvme_clear_etdas(2)"
name: "nvme_clear_etdas"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_clear_etdas/"
description: "nvme_clear_etdas – Clear the Extended Telemetry Data Area 4 Supported bit"
---

<p>nvme_clear_etdas – Clear the Extended Telemetry Data Area 4 Supported bit</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_clear_etdas (int fd , bool *changed );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>changed</dt> 
<dd>boolean to indicate whether or not the host behavior support feature had been changed</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
