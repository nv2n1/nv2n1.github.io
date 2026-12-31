---
title: "puppet-describe(8)"
name: "puppet-describe"
section: "8"
letter: "p"
url: "/docs/linux/man/8-puppet-describe/"
description: "puppet-describe – Display help about resource types"
---

<p><b>puppet-describe</b> - Display help about resource types</p> <h2>SYNOPSIS</h2>
<pre><code>Prints help about Puppet resource types, providers, and metaparameters.</code></pre><h2>USAGE</h2>
<p>puppet describe [-h|--help] [-s|--short] [-p|--providers] [-l|--list] [-m|--meta]</p> <h2>OPTIONS</h2>
<dl> 
<dt>--help</dt> 
<dd>Print this help text</dd> 
<dt>--providers</dt> 
<dd>Describe providers in detail for each type</dd> 
<dt>--list</dt> 
<dd>List all types</dd> 
<dt>--meta</dt> 
<dd>List all metaparameters</dd> 
<dt>--short</dt> 
<dd>List only parameters without detail</dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ puppet describe --list
$ puppet describe file --providers
$ puppet describe user -s -m</pre> <h2>AUTHOR</h2>
<p>David Lutterkort</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011 Puppet Inc., LLC Licensed under the Apache 2.0 License</p>
