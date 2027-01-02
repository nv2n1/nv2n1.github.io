---
title: "Data::DumpXML::Parser(3)"
name: "data-dumpxml-parser"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-dumpxml-parser/"
description: "Data::DumpXML::Parser – Restore data dumped by Data::DumpXML"
---

<p>Data::DumpXML::Parser – Restore data dumped by Data::DumpXML</p> <h2>SYNOPSIS</h2>
<pre><code> use Data::DumpXML::Parser;
 my $p = Data::DumpXML::Parser-&gt;new;
 my $data = $p-&gt;parsefile(shift || "test.xml");</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Data::DumpXML::Parser&quot; is an &quot;XML::Parser&quot; subclass that can recreate the data structure from an XML document produced by &quot;Data::DumpXML&quot;. The <b>parserfile()</b> method returns a reference to an array of the values dumped.</p>
<p>The constructor method <b>new()</b> takes a single additional argument to that of &quot;XML::Parser&quot;:</p>
<dl> 
<dt>Blesser =&gt; CODEREF</dt> 
<dd>A subroutine that is invoked to bless restored objects. The subroutine is invoked with two arguments: a reference to the object, and a string containing the class name. If not provided, the built-in &quot;bless&quot; function is used. <p>For situations where the input file cannot necessarily be trusted and blessing arbitrary Classes might give malicious input the ability to exploit the DESTROY methods of modules used by the code, it is a good idea to provide a no-op blesser:</p>  <pre>  my $p = Data::DumpXML::Parser-&gt;new(Blesser =&gt; sub {});
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Data::DumpXML, XML::Parser</p> <h2>AUTHOR</h2>
<p>Copyright 2001 Gisle Aas.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
