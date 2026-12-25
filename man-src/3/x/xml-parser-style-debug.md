---
title: "XML::Parser::Style::Debug(3)"
name: "xml-parser-style-debug"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-parser-style-debug/"
description: "XML::Parser::Style::Debug – Debug style for XML::Parser"
---

<p>XML::Parser::Style::Debug – Debug style for XML::Parser</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::Parser;
  my $p = XML::Parser-&gt;new(Style =&gt; 'Debug');
  $p-&gt;parsefile('foo.xml');</code></pre><h2>DESCRIPTION</h2>
<p>This just prints out the document in outline form to STDERR. Nothing special is returned by parse.</p>
