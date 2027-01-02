---
title: "rsop-inline-sign(1)"
name: "rsop-inline-sign"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rsop-inline-sign/"
description: "rsop-inline-sign – Creates Inline-Signed Messages"
---

<p>rsop-inline-sign – Creates Inline-Signed Messages</p> <h2>SYNOPSIS</h2>
<pre><code>rsop inline-sign [--no-armor] [--as] [--with-key-password] [--debug] [-h|--help] [KEYS]</code></pre><h2>DESCRIPTION</h2>
<p>Creates Inline-Signed Messages</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--no-armor</b></dt> 
<dd>Don't ASCII-armor output</dd> 
<dt><b>--as</b>=<i>AS</i> [default: binary]</dt> 
<dd>Sign binary data, UTF-8 text, or using the Cleartext Signature Framework</dd> 
<dt><b>--with-key-password</b>=<i>WITH_KEY_PASSWORD</i></dt> 
<dd>Try to decrypt the signing KEYS with these passwords</dd> 
<dt><b>--debug</b></dt> 
<dd>Emit verbose output for debugging</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt>[<i>KEYS</i>]</dt> 
<dd>Keys for signing</dd>
</dl>
