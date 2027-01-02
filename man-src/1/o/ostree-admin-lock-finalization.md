---
title: "ostree-admin-lock-finalization(1)"
name: "ostree-admin-lock-finalization"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-admin-lock-finalization/"
description: "ostree-admin-lock-finalization – Change whether staged deployment will be queued for next boot"
---

<p>ostree-admin-lock-finalization – Change whether staged deployment will be queued for next boot</p> <h2>SYNOPSIS</h2>
<pre><code>ostree admin lock-finalization [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>This command requires a staged deployment. By default, this command ensures the deployment will be set into a &quot;finalization locked&quot; state, which means it will not be queued for the next boot by default.</p>
<p>This is the same as the --lock-finalization argument for ostree admin deploy, which is the recommended way to use this feature in a race-free way.</p>
<p>However more commonly, one will use the --unlock argument for this command to later unlock a deployment which was finalization locked.</p> <h2>OPTIONS</h2>
<p><b>--sysroot</b>=&quot;PATH&quot;</p>
<p>Path to the system to use rather than the current one.</p>
<p><b>--unlock</b>,<b>-u</b></p>
<p>Unlock the deployment finalization state.</p>
