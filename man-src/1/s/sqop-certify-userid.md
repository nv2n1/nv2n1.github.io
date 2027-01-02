---
title: "sqop-certify-userid(1)"
name: "sqop-certify-userid"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sqop-certify-userid/"
description: "sqop-certify-userid – Certify OpenPGP Certificate User IDs"
---

<p>sqop-certify-userid – Certify OpenPGP Certificate User IDs</p> <h2>SYNOPSIS</h2>
<pre><code>sqop certify-userid [--no-armor] &lt;--userid&gt; [--with-key-password] [--no-require-self-sig] [--debug] [-h|--help] [KEYS]</code></pre><h2>DESCRIPTION</h2>
<p>Certify OpenPGP Certificate User IDs</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--no-armor</b></dt> 
<dd>Don't ASCII-armor output</dd> 
<dt><b>--userid</b> <i>&lt;USERID&gt;</i></dt> 
<dd>Certify the specified user IDs</dd> 
<dt><b>--with-key-password</b> <i>&lt;WITH_KEY_PASSWORD&gt;</i></dt> 
<dd>Unlock the keys with these passwords</dd> 
<dt><b>--no-require-self-sig</b></dt> 
<dd>Don't require self-signatures on the user IDs to be certified</dd> 
<dt><b>--debug</b></dt> 
<dd>Emit verbose output for debugging</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt>[<i>KEYS</i>]</dt> 
<dd>Create certifications using these keys</dd>
</dl>
