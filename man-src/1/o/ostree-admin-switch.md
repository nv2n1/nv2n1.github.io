---
title: "ostree-admin-switch(1)"
name: "ostree-admin-switch"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-admin-switch/"
description: "ostree-admin-switch – Construct new tree from current origin and deploy it, if it changed"
---

<p>ostree-admin-switch – Construct new tree from current origin and deploy it, if it changed</p> <h2>SYNOPSIS</h2>
<pre><code>ostree admin switch {REF}</code></pre><h2>DESCRIPTION</h2>
<p>Choose a different REF from the current remote to track. This is the ref that will be &quot;tracked&quot; and upgraded with <b>ostree admin upgrade</b>. Like an upgrade, the operating system state will be preserved.</p> <h2>OPTIONS</h2>
<p><b>--reboot</b>,<b>-r</b></p>
<p>Reboot after a successful switch.</p>
<p><b>--kexec</b>,<b>-k</b></p>
<p>Load new deployment into kexec after a successful switch.</p>
<p><b>--os</b>=&quot;STATEROOT&quot;</p>
<p>Use a different operating system root than the current one.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree admin switch fedostree/20/workstation/gnome/core</b></p>
