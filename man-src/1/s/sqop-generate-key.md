---
title: "sqop-generate-key(1)"
name: "sqop-generate-key"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sqop-generate-key/"
description: "sqop-generate-key – Generates a Secret Key"
---

<p>sqop-generate-key – Generates a Secret Key</p> <h2>SYNOPSIS</h2>
<pre><code>sqop generate-key [--no-armor] [--profile] [--signing-only] [--with-key-password] [--debug] [-h|--help] [USERIDS]</code></pre><h2>DESCRIPTION</h2>
<p>Generates a Secret Key</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--no-armor</b></dt> 
<dd>Don't ASCII-armor output</dd> 
<dt><b>--profile</b> <i>&lt;PROFILE&gt;</i></dt> 
<dd>Select the profile to use for key generation</dd> 
<dt><b>--signing-only</b></dt> 
<dd>Create a signing-only key</dd> 
<dt><b>--with-key-password</b> <i>&lt;WITH_KEY_PASSWORD&gt;</i></dt> 
<dd>Protect the newly generated key with the given password</dd> 
<dt><b>--debug</b></dt> 
<dd>Emit verbose output for debugging</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt>[<i>USERIDS</i>]</dt> 
<dd>UserIDs for the generated key</dd>
</dl>
