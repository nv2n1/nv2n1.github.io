---
title: "dnsjit.lib.parseconf(3)"
name: "dnsjit-lib-parseconf"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-lib-parseconf/"
description: "dnsjit.lib.parseconf – Parse simple config files"
---

<p>dnsjit.lib.parseconf – Parse simple config files</p> <h2>SYNOPSIS</h2>
<pre><code>local conf = require("dnsjit.lib.parseconf").new()
conf:func("config_name", function(k,...)
print(k,...)
end)
conf:file(file)
print(conf:val("another_config_name"))</code></pre><h2>DESCRIPTION</h2>
<p>This module parses simple config files that are based on the config syntax of DSC, drool and parseconf helper library. Each config begins with a <b>name</b> followed by <b>options</b> and ends with a <b>;</b>. Multiple configs can be given on the same line. Valid option types are <i>number</i>, <i>float</i>, <i>string</i>, <i>quoted string</i>. Comments can be added by prefixing the comment with <b>#</b>.</p> <h3>Example</h3><p> # Comment <br/> number 12345; <br/> float 123.456; <br/> string string string; <br/> quoted_string &quot;string string string&quot;; <br/> multi config; on one line;</p> <h3>Functions</h3>
<dl> 
<dt><b>Parseconf.new</b>()</dt> 
<dd>Create a new Parseconf object.</dd> 
<dt><b>Parseconf:log</b>()</dt> 
<dd>Return the Log object to control logging of this instance or module.</dd> 
<dt><b>Parseconf:func</b>(name, func)</dt> 
<dd>Set a function to call when config <i>name</i> is found.</dd> 
<dt><b>Parseconf:file</b>(fn)</dt> 
<dd>Parse the given file.</dd> 
<dt><b>Parseconf:line</b>(l)</dt> 
<dd>Parse the given line.</dd> 
<dt><b>Parseconf:val</b>(name)</dt> 
<dd>Get the value of a config <i>name</i>.</dd>
</dl> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
