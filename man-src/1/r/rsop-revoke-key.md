---
title: "rsop-revoke-key(1)"
name: "rsop-revoke-key"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rsop-revoke-key/"
description: "rsop-revoke-key – Creates a Revocation Certificate"
---

<p>rsop-revoke-key – Creates a Revocation Certificate</p> <h2>SYNOPSIS</h2>
<pre><code>rsop revoke-key [--no-armor] [--with-key-password] [--debug] [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Creates a Revocation Certificate.</p>
<p>Generate a revocation certificate for each Transferable Secret Key found.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--no-armor</b></dt> 
<dd>Don't ASCII-armor output</dd> 
<dt><b>--with-key-password</b>=<i>WITH_KEY_PASSWORD</i></dt> 
<dd>Unlock the keys with these passwords</dd> 
<dt><b>--debug</b></dt> 
<dd>Emit verbose output for debugging</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd>
</dl>
