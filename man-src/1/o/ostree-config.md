---
title: "ostree-config(1)"
name: "ostree-config"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-config/"
description: "ostree-config – Change configuration settings"
---

<p>ostree-config – Change configuration settings</p> <h2>SYNOPSIS</h2>
<p>ostree config get {GROUPNAME.KEYNAME}</p><p>ostree config get {--group=GROUPNAME} {KEYNAME}</p><p>ostree config set {GROUPNAME.KEYNAME} {VALUE}</p><p>ostree config set {--group=GROUPNAME} {KEYNAME} {VALUE}</p><p>ostree config unset {GROUPNAME.KEYNAME}</p><p>ostree config unset {--group=GROUPNAME} {KEYNAME}</p><h2>DESCRIPTION</h2>
<p>•<b>ostree config get</b> displays the value of KEYNAME in the group GROUPNAME</p>

<p>•<b>ostree config set</b> sets the value of KEYNAME in the group GROUPNAME to VALUE.</p>

<p>•<b>ostree config unset</b> removes the key KEYNAME from the group GROUPNAME so that OSTree uses the default value for it. It is not an error for the specified GROUPNAME or KEYNAME not to exist.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree config get core.mode</b></p>
<p>bare</p>
<p><b>$ ostree config set --group='remote &quot;myremote&quot;' url http://example.com/repo</b></p>
<p><b>$ ostree config unset core.lock-timeout-secs</b></p>
