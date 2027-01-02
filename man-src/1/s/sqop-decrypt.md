---
title: "sqop-decrypt(1)"
name: "sqop-decrypt"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sqop-decrypt/"
description: "sqop-decrypt – Decrypts a Message"
---

<p>sqop-decrypt – Decrypts a Message</p> <h2>SYNOPSIS</h2>
<pre><code>sqop decrypt [--session-key-out] [--with-session-key] [--with-password] [--verifications-out] [--verify-with] [--verify-not-before] [--verify-not-after] [--with-key-password] [--debug] [-h|--help] [KEYS]</code></pre><h2>DESCRIPTION</h2>
<p>Decrypts a Message</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--session-key-out</b> <i>&lt;SESSION_KEY_OUT&gt;</i></dt> 
<dd>Write the session key here</dd> 
<dt><b>--with-session-key</b> <i>&lt;WITH_SESSION_KEY&gt;</i></dt> 
<dd>Try to decrypt with this session key</dd> 
<dt><b>--with-password</b> <i>&lt;WITH_PASSWORD&gt;</i></dt> 
<dd>Try to decrypt with this password</dd> 
<dt><b>--verifications-out</b> <i>&lt;VERIFICATIONS_OUT&gt;</i></dt> 
<dd>Write verification result here</dd> 
<dt><b>--verify-with</b> <i>&lt;VERIFY_WITH&gt;</i></dt> 
<dd>Certs for verification</dd> 
<dt><b>--verify-not-before</b> <i>&lt;VERIFY_NOT_BEFORE&gt;</i></dt> 
<dd>Consider signatures before this date invalid</dd> 
<dt><b>--verify-not-after</b> <i>&lt;VERIFY_NOT_AFTER&gt;</i></dt> 
<dd>Consider signatures after this date invalid</dd> 
<dt><b>--with-key-password</b> <i>&lt;WITH_KEY_PASSWORD&gt;</i></dt> 
<dd>Try to decrypt the encryption KEYS with these passwords</dd> 
<dt><b>--debug</b></dt> 
<dd>Emit verbose output for debugging</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt>[<i>KEYS</i>]</dt> 
<dd>Try to decrypt with these keys</dd>
</dl>
