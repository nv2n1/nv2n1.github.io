---
title: "XML::Parser::Style::Objects(3)"
name: "xml-parser-style-objects"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-parser-style-objects/"
description: "XML::Parser::Style::Objects – Objects styler parser"
---

<p>XML::Parser::Style::Objects – Objects styler parser</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::Parser;
  my $p = XML::Parser-&gt;new(Style =&gt; 'Objects', Pkg =&gt; 'MyNode');
  my $tree = $p-&gt;parsefile('foo.xml');</code></pre><h2>DESCRIPTION</h2>
<p>This module implements XML::Parser's Objects style parser.</p>
<p>This is similar to the Tree style, except that a hash object is created for each element. The corresponding object will be in the class whose name is created by appending &quot;::&quot; and the element name to the package set with the Pkg option. Non-markup text will be in the ::Characters class. The contents of the corresponding object will be in an anonymous array that is the value of the Kids property for that object.</p> <h2>SEE ALSO</h2>
<p>XML::Parser::Style::Tree</p>
