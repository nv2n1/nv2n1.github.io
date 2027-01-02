---
title: "RDF::TrineX::Parser::RDFa(3)"
name: "rdf-trinex-parser-rdfa"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trinex-parser-rdfa/"
description: "RDF::TrineX::Parser::RDFa – RDF::Trine::Parser-compatible interface for RDF::RDFa::Parser"
---

<p>RDF::TrineX::Parser::RDFa – RDF::Trine::Parser-compatible interface for RDF::RDFa::Parser</p> <h2>DESCRIPTION</h2>
<p>While RDF::RDFa::Parser is a good RDFa parser, its interface is a tad... shall we say... crufty.</p>
<p>RDF::TrineX::Parser::RDFa provides a much nicer interface, and is a subclass of RDF::Trine::Parser, so you get super-polymorphic benefits. Yay!</p> <h3>Class Method</h3>
<dl> 
<dt>&quot;parse_url_into_model($url, $model, %args)&quot;</dt> 
<dd>As per the method of the same name in RDF::Trine::Parser, this retrieves the URL and parses it into a model. <p>Unlike RDF::Trine::Parser, this method always assumes you're trying to parse some variety of RDFa.</p> </dd>
</dl> <h3>Constructor</h3>
<dl> 
<dt>&quot;new(%options)&quot;</dt> 
<dd>Constructs a new RDF::TrineX::Parser::RDFa parser. <p>The two important options are flavour (which defaults to 'xhtml') and version (which defaults to '1.1'). Other options are documented in RDF::RDFa::Parser::Config.</p> <p>Let's imagine that you want to parse RDFa 1.1 in HTML5, and you want to also parse the &quot;role&quot;, &quot;longdesc&quot; and &quot;cite&quot; attibutes (which are not strictly part of RDFa, but nevertheless often interesting). Then you'd use:</p>  <pre>  my $parser = RDF::TrineX::Parser::RDFa-&gt;new(
    flavour        =&gt; 'html5',
    version        =&gt; '1.1',
    role_attr      =&gt; 1,
    longdesc_attr  =&gt; 1,
    cite_attr      =&gt; 1,
  );
    </pre> </dd>
</dl> <h3>Object Methods</h3>
<p>The following methods are supported, as documented in RDF::Trine::Parser.</p>
<dl> 
<dt>&quot;parse_into_model($base_uri, $data, $model [,context =&gt; $context])&quot;</dt> 
 
<dt>&quot;parse($base_uri, $data, \&amp;handler)&quot;</dt> 
 
<dt>&quot;parse_file_into_model($base_uri, $fh, $model [,context =&gt; $context])&quot;</dt> 
 
<dt>&quot;parse_file($base_uri, $fh, \&amp;handler)&quot;</dt> 

</dl>
<p>The following additional methods are supported:</p>
<dl> 
<dt>&quot;rdfa_flavour&quot;</dt> 
<dd>Returns the RDFa host language being used.</dd> 
<dt>&quot;rdfa_version&quot;</dt> 
<dd>Returns the RDFa version number being used.</dd>
</dl> <h3>Subclasses</h3>
<p>The following subclasses of RDF::TrineX::Parser::RDFa exist:</p>
<dl> 
<dt>RDF::TrineX::Parser::XHTML_RDFa10</dt> 
 
<dt>RDF::TrineX::Parser::HTML32_RDFa10</dt> 
 
<dt>RDF::TrineX::Parser::HTML4_RDFa10</dt> 
 
<dt>RDF::TrineX::Parser::HTML5_RDFa10</dt> 
 
<dt>RDF::TrineX::Parser::XHTML5_RDFa10</dt> 
 
<dt>RDF::TrineX::Parser::Atom_RDFa10</dt> 
 
<dt>RDF::TrineX::Parser::DataRSS_RDFa10</dt> 
 
<dt>RDF::TrineX::Parser::SVG_RDFa10</dt> 
 
<dt>RDF::TrineX::Parser::XML_RDFa10</dt> 
 
<dt>RDF::TrineX::Parser::OpenDocument_RDFa10</dt> 
 
<dt>RDF::TrineX::Parser::XHTML_RDFa11</dt> 
 
<dt>RDF::TrineX::Parser::HTML32_RDFa11</dt> 
 
<dt>RDF::TrineX::Parser::HTML4_RDFa11</dt> 
 
<dt>RDF::TrineX::Parser::HTML5_RDFa11</dt> 
 
<dt>RDF::TrineX::Parser::XHTML5_RDFa11</dt> 
 
<dt>RDF::TrineX::Parser::Atom_RDFa11</dt> 
 
<dt>RDF::TrineX::Parser::DataRSS_RDFa11</dt> 
 
<dt>RDF::TrineX::Parser::SVG_RDFa11</dt> 
 
<dt>RDF::TrineX::Parser::XML_RDFa11</dt> 
 
<dt>RDF::TrineX::Parser::OpenDocument_RDFa11</dt> 

</dl>
<p>By using these classes, you can skip the need to pass the 'flavour' and 'version' options to the constructor. For example:</p>

<pre>  my $parser = RDF::TrineX::Parser::HTML5_RDFa11-&gt;new(
    role_attr      =&gt; 1,
    longdesc_attr  =&gt; 1,
    cite_attr      =&gt; 1,
  );
</pre>
<p>Note that these are classes, but they are not modules. You should not attempt to load them with &quot;require&quot; or &quot;use&quot;.</p> <h2>SEE ALSO</h2>
<p>RDF::Trine::Parser, RDF::RDFa::Parser, RDF::RDFa::Parser::Config.</p>
<p>&lt;http://www.perlrdf.org/&gt;, &lt;http://rdfa.info/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2012 Toby Inkster</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
