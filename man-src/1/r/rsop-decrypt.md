---
title: "rsop-decrypt(1)"
name: "rsop-decrypt"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rsop-decrypt/"
description: "rsop-decrypt – Decrypts a Message"
---

<p>rsop-decrypt – Decrypts a Message</p> <h2>SYNOPSIS</h2>
<pre><code>rsop decrypt [--session-key-out] [--with-session-key] [--with-password] [--verifications-out] [--verify-with] [--verify-not-before] [--verify-not-after] [--with-key-password] [--debug] [-h|--help] [KEYS]</code></pre><h2>DESCRIPTION</h2>
<p>Decrypts a Message</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--session-key-out</b>=<i>SESSION_KEY_OUT</i></dt> 
<dd>Write the session key here</dd> 
<dt><b>--with-session-key</b>=<i>WITH_SESSION_KEY</i></dt> 
<dd>Try to decrypt with this session key</dd> 
<dt><b>--with-password</b>=<i>WITH_PASSWORD</i></dt> 
<dd>Try to decrypt with this password</dd> 
<dt><b>--verifications-out</b>=<i>VERIFICATIONS_OUT</i></dt> 
<dd>Write verification result here</dd> 
<dt><b>--verify-with</b>=<i>VERIFY_WITH</i></dt> 
<dd>Certs for verification</dd> 
<dt><b>--verify-not-before</b>=<i>VERIFY_NOT_BEFORE</i></dt> 
<dd>Consider signatures before this date invalid</dd> 
<dt><b>--verify-not-after</b>=<i>VERIFY_NOT_AFTER</i></dt> 
<dd>Consider signatures after this date invalid</dd> 
<dt><b>--with-key-password</b>=<i>WITH_KEY_PASSWORD</i></dt> 
<dd>Try to decrypt the encryption KEYS with these passwords</dd> 
<dt><b>--debug</b></dt> 
<dd>Emit verbose output for debugging</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt>[<i>KEYS</i>]</dt> 
<dd>Try to decrypt with these keys</dd>
</dl>
