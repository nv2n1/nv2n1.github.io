---
title: "Test::Lintian::ConfigFile(3)"
name: "test-lintian-configfile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-lintian-configfile/"
description: "Test::Lintian::ConfigFile – generic helper routines for colon-delimited configuration files"
---

<p>Test::Lintian::ConfigFile -- generic helper routines for colon-delimited configuration files</p> <h2>SYNOPSIS</h2>
<pre><code>use Test::Lintian::ConfigFile qw(read_config); my $desc = read_config('t/tags/testname/desc');</code></pre><h2>DESCRIPTION</h2>
<p>Routines for dealing with colon-delimited configuration files.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>read_config(PATH, HASHREF)</dt> 
<dd>Reads the configuration file located at PATH into a hash and returns it. When also passed a HASHREF, will fill that instead.</dd> 
<dt>write_config(TEST_CASE, PATH)</dt> 
<dd>Write the config described by hash reference TEST_CASE to the file named PATH.</dd>
</dl>
