---
title: "schema2example(1)"
name: "schema2example"
section: "1"
letter: "s"
url: "/docs/linux/man/1-schema2example/"
description: "schema2example – convert XML schema knowledge into Perl or XML examples"
---

<p>schema2example – convert XML schema knowledge into Perl or XML examples</p> <h2>SYNOPSIS</h2>
<pre><code> schema2example xml-file schema-file(s)  &gt;outfile
 schema2example -x xml-file -s schema-file(s) -o outfile</code></pre><h2>DESCRIPTION</h2>
<p>XML schemas are quite hard to read, certainly when multiple name-spaces are involved. The <b>template()</b> function in XML::Compile::Schema function can help displaying the expected structure of a message; this module is a wrapper around that function.</p> <h3>Options</h3>
<p>You can either specify an XML message filename and one or more schema filenames as arguments, or use the options.</p>
<dl> 
<dt>--xml|-x filename</dt> 
<dd>The file which contains the xml message. A single dash means &quot;stdin&quot;.</dd> 
<dt>--schema|-s filename(s)</dt> 
<dd>This option can be repeated, or the filenames separated by comma's, if you have more than one schema file to parse. All imported and included schema components have to be provided explicitly.</dd> 
<dt>--type|-t TYPE</dt> 
<dd>The type of the root element, required if the XML is not namespaceo qualified, although the schema is. If not specified, the root element is automatically inspected. <p>The TYPE notation is &quot;{namespace}localname&quot;. Be warned to use quoting on the UNIX command-line, because curly braces have a special meaning for the shell.</p> </dd> 
<dt>--output|-o filename</dt> 
<dd>By default, the output is to stdout.</dd> 
<dt>--show STRING</dt> 
<dd>A comma separated list of comment components which should be included, by default &quot;ALL&quot;. An empty string or &quot;NONE&quot; will exclude all comments. The STRING can also be a comma separated combination of &quot;struct&quot;, &quot;type&quot;, &quot;occur&quot;, and &quot;facets&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Perl's XML-Compile distribution. Website: <i>http://perl.overmeer.net/xml-compile/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2008 by Mark Overmeer. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://www.perl.com/perl/misc/Artistic.html</i></p>
