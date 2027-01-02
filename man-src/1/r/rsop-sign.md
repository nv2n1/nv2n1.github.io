---
title: "rsop-sign(1)"
name: "rsop-sign"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rsop-sign/"
description: "rsop-sign – Creates Detached Signatures"
---

<p>rsop-sign – Creates Detached Signatures</p> <h2>SYNOPSIS</h2>
<pre><code>rsop sign [--no-armor] [--as] [--micalg-out] [--with-key-password] [--debug] [-h|--help] [KEYS]</code></pre><h2>DESCRIPTION</h2>
<p>Creates Detached Signatures</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--no-armor</b></dt> 
<dd>Don't ASCII-armor output</dd> 
<dt><b>--as</b>=<i>AS</i> [default: binary]</dt> 
<dd>Sign binary data or UTF-8 text</dd> 
<dt><b>--micalg-out</b>=<i>MICALG_OUT</i></dt> 
<dd>Emit the digest algorithm used to the specified file</dd> 
<dt><b>--with-key-password</b>=<i>WITH_KEY_PASSWORD</i></dt> 
<dd>Try to decrypt the signing KEYS with these passwords</dd> 
<dt><b>--debug</b></dt> 
<dd>Emit verbose output for debugging</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt>[<i>KEYS</i>]</dt> 
<dd>Keys for signing</dd>
</dl>
