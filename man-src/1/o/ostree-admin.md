---
title: "ostree-admin(1)"
name: "ostree-admin"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-admin/"
description: "ostree-admin – Use one of the ostree admin commands"
---

<p>ostree-admin – Use one of the ostree admin commands</p> <h2>SYNOPSIS</h2>
<pre><code>ostree admin {SUBCOMMAND}</code></pre><h2>DESCRIPTION</h2>
<p>Use ostree admin subcommands.</p> <h2>SUBCOMMANDS</h2>
<p>•<b>cleanup</b></p>

<p>•<b>config-diff</b></p>

<p>•<b>deploy</b></p>

<p>•<b>init-fs</b></p>

<p>•<b>instutil</b></p>

<p>•<b>os-init</b></p>

<p>•<b>pin</b></p>

<p>•<b>post-copy</b></p>

<p>•<b>set-origin</b></p>

<p>•<b>status</b></p>

<p>•<b>switch</b></p>

<p>•<b>undeploy</b></p>

<p>•<b>unlock</b></p>

<p>•<b>upgrade</b></p>
<p>View manpages for each admin subcommand using, for example:</p>
<p><b>$ man ostree-admin cleanup</b></p> <h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p>
<p>Usage help</p>
<p><b>--sysroot</b>=&quot;PATH&quot;</p>
<p>Creates a new OSTree sysroot at PATH</p>
<p><b>--print-current-dir</b></p>
<p>Prints the full path to the deployment directory for the currently active deployment in the specified sysroot to standard out. This is incompatible with specifying a subcommand.</p>
