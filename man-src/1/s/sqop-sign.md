---
title: "sqop-sign(1)"
name: "sqop-sign"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sqop-sign/"
description: "sqop-sign – Creates Detached Signatures"
---

<p>sqop-sign – Creates Detached Signatures</p> <h2>SYNOPSIS</h2>
<pre><code>sqop sign [--no-armor] [--as] [--micalg-out] [--with-key-password] [--debug] [-h|--help] [KEYS]</code></pre><h2>DESCRIPTION</h2>
<p>Creates Detached Signatures</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--no-armor</b></dt> 
<dd>Don't ASCII-armor output</dd> 
<dt><b>--as</b> <i>&lt;AS&gt;</i> [default: binary]</dt> 
<dd>Sign binary data or UTF-8 text</dd> 
<dt><b>--micalg-out</b> <i>&lt;MICALG_OUT&gt;</i></dt> 
<dd>Emit the digest algorithm used to the specified file</dd> 
<dt><b>--with-key-password</b> <i>&lt;WITH_KEY_PASSWORD&gt;</i></dt> 
<dd>Try to decrypt the signing KEYS with these passwords</dd> 
<dt><b>--debug</b></dt> 
<dd>Emit verbose output for debugging</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt>[<i>KEYS</i>]</dt> 
<dd>Keys for signing</dd>
</dl>
