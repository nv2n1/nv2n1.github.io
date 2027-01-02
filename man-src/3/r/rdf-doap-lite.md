---
title: "RDF::DOAP::Lite(3)"
name: "rdf-doap-lite"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-doap-lite/"
description: "RDF::DOAP::Lite – write DOAP data quickly and easily"
---

<p>RDF::DOAP::Lite – write DOAP data quickly and easily</p> <h2>SYNOPSIS</h2>
<pre><code>   use CPAN::Changes;
   use CPAN::Meta;
   use RDF::DOAP::Lite;
   
   my $changes = CPAN::Changes-&gt;load('Changes');
   my $meta    = CPAN::Meta-&gt;load_file('META.json');
   my $doap    = RDF::DOAP::Lite-&gt;new(meta =&gt; $meta, changes =&gt; $changes);
   
   $doap-&gt;doap_ttl('doap.ttl');
   $doap-&gt;doap_xml('doap.xml');</code></pre><h2>DESCRIPTION</h2>
<p>This is a small companion module to RDF::DOAP, enabling you to output DOAP data easily from standard CPAN distribution files.</p> <h3>The Straight DOAP</h3>
<p>So what is DOAP? This explanation is lifted from Wikipedia &lt;http://en.wikipedia.org/wiki/DOAP&gt;.</p>
<p><i>DOAP (Description of a Project) is an RDF Schema and XML vocabulary</i> <i>to describe software projects, in particular free and open source</i> <i>software.</i></p>
<p><i>It was created and initially developed by Edd Dumbill to convey</i> <i>semantic information associated with open source software projects.</i></p>
<p><i>It is currently used in the Mozilla Foundation's project page and</i> <i>in several other software repositories, notably the Python Package</i> <i>Index.</i></p> <h3>Constructor</h3>
<dl> 
<dt>new(%attributes)</dt> 
<dd>Moose-style constructor (though this module does not use Moose).</dd>
</dl> <h3>Attributes</h3>
<dl> 
<dt>&quot;meta&quot;</dt> 
<dd>This is a required attribute; a CPAN::Meta object.</dd> 
<dt>&quot;changes&quot;</dt> 
<dd>This is an optional attribute; a CPAN::Changes object.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>doap_ttl($file)</dt> 
<dd>Writes DOAP data in the Turtle serialization to the file. The file may be provided as a filename (string) or a file handle.</dd> 
<dt>doap_xml($file)</dt> 
<dd>Writes DOAP data in the RDF/XML serialization to the file. The file may be provided as a filename (string) or a file handle.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=RDF-DOAP-Lite&gt;.</p> <h2>SEE ALSO</h2>
<p>This module comes with a bundled command-line tool, cpan2doap.</p>
<p>For parsing DOAP data, see RDF::DOAP.</p>
<p>For general RDF processing, use RDF::Trine and RDF::Query.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
