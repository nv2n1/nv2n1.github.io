---
title: "rsop-encrypt(1)"
name: "rsop-encrypt"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rsop-encrypt/"
description: "rsop-encrypt – Encrypts a Message"
---

<p>rsop-encrypt – Encrypts a Message</p> <h2>SYNOPSIS</h2>
<pre><code>rsop encrypt [--no-armor] [--profile] [--as] [--with-password] [--sign-with] [--with-key-password] [--session-key-out] [--debug] [-h|--help] [CERTS]</code></pre><h2>DESCRIPTION</h2>
<p>Encrypts a Message</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--no-armor</b></dt> 
<dd>Don't ASCII-armor output</dd> 
<dt><b>--profile</b>=<i>PROFILE</i></dt> 
<dd>Select the profile to use for encryption</dd> 
<dt><b>--as</b>=<i>AS</i> [default: binary]</dt> 
<dd>Encrypt binary data or UTF-8 text</dd> 
<dt><b>--with-password</b>=<i>WITH_PASSWORD</i></dt> 
<dd>Encrypt with passwords</dd> 
<dt><b>--sign-with</b>=<i>SIGN_WITH</i></dt> 
<dd>Keys for signing</dd> 
<dt><b>--with-key-password</b>=<i>WITH_KEY_PASSWORD</i></dt> 
<dd>Try to decrypt the signing KEYS with these passwords</dd> 
<dt><b>--session-key-out</b>=<i>SESSION_KEY_OUT</i></dt> 
<dd>Write the session key here</dd> 
<dt><b>--debug</b></dt> 
<dd>Emit verbose output for debugging</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt>[<i>CERTS</i>]</dt> 
<dd>Encrypt for these certs</dd>
</dl>
