---
title: "rsop-update-key(1)"
name: "rsop-update-key"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rsop-update-key/"
description: "rsop-update-key – Keep a Secret Key Up-To-Date"
---

<p>rsop-update-key – Keep a Secret Key Up-To-Date</p> <h2>SYNOPSIS</h2>
<pre><code>rsop update-key [--no-armor] [--signing-only] [--no-added-capabilities] [--with-key-password] [--merge-certs] [--debug] [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Keep a Secret Key Up-To-Date</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--no-armor</b></dt> 
<dd>Don't ASCII-armor output</dd> 
<dt><b>--signing-only</b></dt> 
<dd>Don't make the updated key encryption-capable if it isn't already</dd> 
<dt><b>--no-added-capabilities</b></dt> 
<dd>Don't advertise support for capabilities that aren't already advertised by the key</dd> 
<dt><b>--with-key-password</b>=<i>WITH_KEY_PASSWORD</i></dt> 
<dd>Unlock the keys with these passwords</dd> 
<dt><b>--merge-certs</b>=<i>MERGE_CERTS</i></dt> 
<dd>Merge updates into the key</dd> 
<dt><b>--debug</b></dt> 
<dd>Emit verbose output for debugging</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd>
</dl>
