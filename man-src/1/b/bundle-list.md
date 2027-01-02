---
title: "bundle-list(1)"
name: "bundle-list"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-list/"
description: "bundle-list – List all the gems in the bundle"
---

<p><b>bundle-list</b> - List all the gems in the bundle</p> <h2>SYNOPSIS</h2>
<pre><code>bundle list [--name-only] [--paths] [--without-group=GROUP[ GROUP...]] [--only-group=GROUP[ GROUP...]]</code></pre><h2>DESCRIPTION</h2>
<p>Prints a list of all the gems in the bundle including their version.</p>
<p>Example:</p>
<p>bundle list --name-only</p>
<p>bundle list --paths</p>
<p>bundle list --without-group test</p>
<p>bundle list --only-group dev</p>
<p>bundle list --only-group dev test --paths</p>
<p>bundle list --format json</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name-only</b></dt> 
<dd>Print only the name of each gem.</dd> 
<dt><b>--paths</b></dt> 
<dd>Print the path to each gem in the bundle.</dd> 
<dt><b>--without-group=&lt;list&gt;</b></dt> 
<dd>A space-separated list of groups of gems to skip during printing.</dd> 
<dt><b>--only-group=&lt;list&gt;</b></dt> 
<dd>A space-separated list of groups of gems to print.</dd> 
<dt><b>--format=FORMAT</b></dt> 
<dd>Format output ('json' is the only supported format)  </dd>
</dl>
