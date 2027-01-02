---
title: "ostree-admin-set-origin(1)"
name: "ostree-admin-set-origin"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-admin-set-origin/"
description: "ostree-admin-set-origin – Change the \"origin\" (location for upgrades)"
---

<p>ostree-admin-set-origin – Change the &quot;origin&quot; (location for upgrades)</p> <h2>SYNOPSIS</h2>
<pre><code>ostree admin set-origin {REMOTENAME} {URL} [BRANCH]</code></pre><h2>DESCRIPTION</h2>
<p>Add a new remote named <i>REMOTENAME</i> (if it does not already exist). Then change the origin file for the current deployment. This is the ref that will be &quot;tracked&quot; and upgraded with <b>ostree admin upgrade</b>.</p> <h2>OPTIONS</h2>
<p><b>--set</b>=KEY=VALUE</p>
<p>Set an option for the remote.</p>
<p><b>--index</b>=INDEX</p>
<p>Change the origin of the deployment numbered <i>INDEX</i> (starting from 0).</p> <h2>EXAMPLE</h2>
<p><b>$ ostree admin set-origin exampleos http://os.example.com/repo exampleos/10.0/main/router</b></p>
