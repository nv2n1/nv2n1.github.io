---
title: "RDF::Trine::Parser::OwlFn(3)"
name: "rdf-trine-parser-owlfn"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-parser-owlfn/"
description: "RDF::Trine::Parser::OwlFn – OWL Functional Syntax Parser"
---

<p>RDF::Trine::Parser::OwlFn – OWL Functional Syntax Parser</p> <h2>SYNOPSIS</h2>
<pre><code>        use RDF::Trine::Parser;
        my $parser = RDF::Trine::Parser-&gt;new('owlfn');
        $parser-&gt;parse_into_model($base_uri, $data, $model);</code></pre><h2>DESCRIPTION</h2> <h3>Methods</h3>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Parser class.</p>
<dl> 
<dt>&quot;new(\%options)&quot;</dt> 
<dd>The only option supported is &quot;filter&quot; which can be used to tell the parser to ignore certain potentially boring triples.  <pre>  $flt = RDF::Trine::Parser::OwlFn::ANNOTATION
       + RDF::Trine::Parser::OwlFn::ANNOTATION_ANNOTATION;
  $parser = RDF::Trine::Parser-&gt;new('owlfn', filter=&gt;$flt);
    </pre> <p>The following constants are defined for filtering purposes:</p> </dd>
</dl> <ul> <li>&quot;ANNOTATION&quot; - axiom annotations</li> <li>&quot;ONTOLOGY_ANNOTATION&quot; - ontology annotations</li> <li>&quot;ANNOTATION_ANNOTATION&quot; - annotation annotations</li>
</ul> 
<p>The usual &quot;parse_*&quot; methods accept an argument &quot;prefix_handler&quot; which can take a coderef which is called every time a prefix is defined by the ontology being parsed. The coderef is called with two arguments: the prefix being defined (including trailing colon), and the full URI as a string.</p>
<p>The &quot;parse_*&quot; methods return a string containing the remainder of the input (i.e. potentially a tail which could not be parsed).</p> <h2>SEE ALSO</h2>
<p>RDF::Closure, RDF::Trine::Parser.</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under any of the following licences:</p>
<ul> <li>The Artistic License 1.0 &lt;http://www.perlfoundation.org/artistic_license_1_0&gt;.</li> <li>The GNU General Public License Version 1 &lt;http://www.gnu.org/licenses/old-licenses/gpl-1.0.txt&gt;, or (at your option) any later version.</li> <li>The W3C Software Notice and License &lt;http://www.w3.org/Consortium/Legal/2002/copyright-software-20021231&gt;.</li> <li>The Clarified Artistic License &lt;http://www.ncftp.com/ncftp/doc/LICENSE.txt&gt;.</li>
</ul> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
