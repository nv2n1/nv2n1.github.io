---
title: "cpan2doap(1)"
name: "cpan2doap"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpan2doap/"
description: "cpan2doap – generate DOAP data from a CPAN distribution's root directory"
---

<p>cpan2doap – generate DOAP data from a CPAN distribution's root directory</p> <h2>SYNPOSIS</h2>
<p><b>cpan2doap</b> [options]</p> <h2>DESCRIPTION</h2>
<p>The <b>cpan2doap</b> command generates DOAP data in either RDF/XML or Turtle serialization from the 'META.json' and 'Changes' files often found in a CPAN distribution's root directory.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--meta-file=F, -m F</b></dt> 
<dd>Input file name conforming to CPAN::Meta::Spec. Defaults to 'META.json'.</dd> 
<dt><b>--changes-file=F, -c F</b></dt> 
<dd>Input file name conforming to CPAN::Changes::Spec. Defaults to 'Changes'.</dd> 
<dt><b>--output-file=F, -o F</b></dt> 
<dd>File name for output. Defaults to 'doap.rdf'.</dd> 
<dt><b>--output-format=X</b></dt> 
<dd>Output format. One of 'xml', 'ttl' or 'auto'.</dd> 
<dt><b>--help, --usage, -h</b></dt> 
<dd>Shows help.</dd> 
<dt><b>--version, -V</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>EXAMPLES</h2>
<p>For many distributions, accepting the defaults is adequate:</p>

<pre>        cpan2doap
</pre>
<p>For older distributions which use 'META.yml' instead of 'META.json':</p>

<pre>        cpan2doap -m META.yml
</pre>
<p>To output data in Turtle format (less verbose than RDF/XML):</p>

<pre>        cpan2doap -o doap.ttl
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=RDF-DOAP-Lite&gt;.</p> <h2>SEE ALSO</h2>
<p>RDF::DOAP::Lite.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
