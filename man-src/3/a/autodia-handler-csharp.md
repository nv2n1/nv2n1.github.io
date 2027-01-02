---
title: "Autodia::Handler::CSharp(3)"
name: "autodia-handler-csharp"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autodia-handler-csharp/"
description: "Autodia::Handler::CSharp – AutoDia handler for C#"
---

<p>Autodia::Handler::CSharp – AutoDia handler for C#</p> <h2>INTRODUCTION</h2>
<p>This module parses files into a Diagram Object, which all handlers use. The role of the handler is to parse through the file extracting information such as Class names, attributes, methods and properties.</p> <h2>CONSTRUCTION METHOD</h2>
<p>use Autodia::Handler::CSharp;</p>
<p>my $handler = Autodia::Handler::CSharp-&gt;New(\%Config);</p>
<p>This creates a new handler using the Configuration hash to provide rules selected at the command line.</p> <h2>ACCESS METHODS</h2>
<p>This parses the named file and returns 1 if successful or 0 if the file could not be opened.</p>
<p>$handler-&gt;<b>output_xml()</b>; # interpolates values into an xml or html template</p>
<p>$handler-&gt;<b>output_graphviz()</b>; # generates a gif file via graphviz</p> <h2>AUTHOR</h2>
<p>Sean Dague &lt;sean@dague.net&gt;</p> <h2>MAINTAINER</h2>
<p>Aaron Trevena</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 Sean Dague Copyright 2001 - 2006 Aaron Trevena</p>
