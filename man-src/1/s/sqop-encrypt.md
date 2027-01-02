---
title: "sqop-encrypt(1)"
name: "sqop-encrypt"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sqop-encrypt/"
description: "sqop-encrypt – Encrypts a Message"
---

<p>sqop-encrypt – Encrypts a Message</p> <h2>SYNOPSIS</h2>
<pre><code>sqop encrypt [--no-armor] [--profile] [--as] [--with-password] [--sign-with] [--with-key-password] [--session-key-out] [--debug] [-h|--help] [CERTS]</code></pre><h2>DESCRIPTION</h2>
<p>Encrypts a Message</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--no-armor</b></dt> 
<dd>Don't ASCII-armor output</dd> 
<dt><b>--profile</b> <i>&lt;PROFILE&gt;</i></dt> 
<dd>Select the profile to use for encryption</dd> 
<dt><b>--as</b> <i>&lt;AS&gt;</i> [default: binary]</dt> 
<dd>Encrypt binary data or UTF-8 text</dd> 
<dt><b>--with-password</b> <i>&lt;WITH_PASSWORD&gt;</i></dt> 
<dd>Encrypt with passwords</dd> 
<dt><b>--sign-with</b> <i>&lt;SIGN_WITH&gt;</i></dt> 
<dd>Keys for signing</dd> 
<dt><b>--with-key-password</b> <i>&lt;WITH_KEY_PASSWORD&gt;</i></dt> 
<dd>Try to decrypt the signing KEYS with these passwords</dd> 
<dt><b>--session-key-out</b> <i>&lt;SESSION_KEY_OUT&gt;</i></dt> 
<dd>Write the session key here</dd> 
<dt><b>--debug</b></dt> 
<dd>Emit verbose output for debugging</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt>[<i>CERTS</i>]</dt> 
<dd>Encrypt for these certs</dd>
</dl>
