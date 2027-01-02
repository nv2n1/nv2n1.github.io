---
title: "MARC::Charset::Compiler(3)"
name: "marc-charset-compiler"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-charset-compiler/"
description: "MARC::Charset::Compiler – compile XML mapping rules from LoC"
---

<p>MARC::Charset::Compiler – compile XML mapping rules from LoC</p> <h2>SYNOPSIS</h2>
<pre><code>    $compiler = MARC::Charset::Compiler-&gt;new();
    $table = $compiler-&gt;compile('codetables.xml');</code></pre><h2>DESCRIPTION</h2>
<p>MARC::Charset uses mapping rules from the Library of Congress for generating a MARC::Charset::Table for looking up utf8 values based on the source MARC-8 character set and the character.</p>  <h2><b>new()</b></h2>
<p>The constructor.</p> <h2><b>compile()</b></h2>
<p>Pass in the path to an XML file to compile.</p>
