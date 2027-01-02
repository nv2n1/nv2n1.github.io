---
title: "ckb-next-daemon(8)"
name: "ckb-next-daemon"
section: "8"
letter: "c"
url: "/docs/linux/man/8-ckb-next-daemon/"
description: "ckb-next-daemon – Corsair RGB driver daemon"
---

<p>ckb-next-daemon – Corsair RGB driver daemon</p> <h2>SYNOPSIS</h2>
<pre><code>ckb-next-daemon [--gid=&lt;gid&gt;] [--hwload=&lt;always|try|never&gt;] [--nonotify] [--nobind] [--nonroot]</code></pre><h2>DESCRIPTION</h2>
<p>See <i>https://github.com/ckb-next/ckb-next/blob/master/DAEMON.md</i> for full instructions.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--gid</b>=<i>&lt;gid&gt;</i></dt> 
<dd>Restrict access to /dev/input/ckb* nodes to users in group <i>&lt;gid&gt;</i>.</dd> 
<dt><b>--hwload</b>=<i>&lt;always|</i><b><i>try</i></b><i>|never&gt;</i></dt> 
<dd>--hwload=<i>always</i> will force loading of stored hardware profiles on compatible devices. May result in long startup times. <br/> --hwload=<i>try</i> will try to load the profiles, but give up if not immediately successful (default). <br/> --hwload=<i>never</i> will ignore hardware profiles completely.</dd> 
<dt><b>--nonotify</b></dt> 
<dd>Disables key monitoring/notifications. Note that this makes reactive lighting impossible.</dd> 
<dt><b>--nobind</b></dt> 
<dd>Disables all key rebinding, macros, and notifications. Implies <b>--nonotify</b>.</dd> 
<dt><b>--nonroot</b></dt> 
<dd>Allows running <b>ckb-next-daemon</b> as a non root user. This will almost certainly not work. Use only if you know what you're doing.</dd>
</dl>
