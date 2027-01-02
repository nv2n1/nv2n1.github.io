---
title: "ostree-admin-pin(1)"
name: "ostree-admin-pin"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-admin-pin/"
description: "ostree-admin-pin – Explicitly retain deployment at a given index"
---

<p>ostree-admin-pin – Explicitly retain deployment at a given index</p> <h2>SYNOPSIS</h2>
<pre><code>ostree admin pin {INDEX}</code></pre><h2>DESCRIPTION</h2>
<p>Ensures the deployment at INDEX, will not be garbage collected by default. This is termed &quot;pinning&quot;. If the -u option is provided, undoes a pinning operation. INDEX can be &gt;= 0 or one of booted, pending or rollback strings.</p> <h2>OPTIONS</h2>
<p><b>--unpin</b>,<b>-u</b></p>
<p>Undoes a pinning operation.</p>
