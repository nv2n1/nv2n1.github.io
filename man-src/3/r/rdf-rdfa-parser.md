---
title: "RDF::RDFa::Parser(3)"
name: "rdf-rdfa-parser"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-rdfa-parser/"
description: "RDF::RDFa::Parser – flexible RDFa parser"
---

<p>RDF::RDFa::Parser – flexible RDFa parser</p> <h2>SYNOPSIS</h2>
<p>If you're wanting to work with an RDF::Trine::Model that can be queried with SPARQL, etc:</p><pre><code> use RDF::RDFa::Parser;
 my $url     = 'http://example.com/document.html';
 my $options = RDF::RDFa::Parser::Config-&gt;new('xhtml', '1.1');
 my $rdfa    = RDF::RDFa::Parser-&gt;new_from_url($url, $options);
 my $model   = $rdfa-&gt;graph;</code></pre><p>For dealing with local data:</p><pre><code> use RDF::RDFa::Parser;
 my $base_url = 'http://example.com/document.html';
 my $options  = RDF::RDFa::Parser::Config-&gt;new('xhtml', '1.1');
 my $rdfa     = RDF::RDFa::Parser-&gt;new($markup, $base_url, $options);
 my $model    = $rdfa-&gt;graph;</code></pre><p>A simple set of operations for working with Open Graph Protocol data:</p><pre><code> use RDF::RDFa::Parser;
 my $url     = 'http://www.rottentomatoes.com/m/net/';
 my $options = RDF::RDFa::Parser::Config-&gt;tagsoup;
 my $rdfa    = RDF::RDFa::Parser-&gt;new_from_url($url, $options);
 print $rdfa-&gt;opengraph('title') . "\n";
 print $rdfa-&gt;opengraph('image') . "\n";</code></pre><h2>DESCRIPTION</h2>
<p>RDF::TrineX::Parser::RDFa provides a saner interface for this module. If you are new to parsing RDFa with Perl, then that's the best place to start.</p> <h3>Forthcoming API Changes</h3>
<p>Some of the logic regarding host language and RDFa version guessing is likely to be removed from RDF::RDFa::Parser and RDF::RDFa::Parser::Config, and shifted into RDF::TrineX::Parser::RDFa instead.</p> <h3>Constructors</h3>
<dl> 
<dt>&quot;$p = RDF::RDFa::Parser-&gt;new($markup, $base, [$config], [$storage])&quot;</dt> 
<dd>This method creates a new RDF::RDFa::Parser object and returns it. <p>The $markup variable may contain an XHTML/XML string, or a XML::LibXML::Document. If a string, the document is parsed using XML::LibXML::Parser or HTML::HTML5::Parser, depending on the configuration in $config. XML well-formedness errors will cause the function to die.</p> <p>$base is a URL used to resolve relative links found in the document.</p> <p>$config optionally holds an RDF::RDFa::Parser::Config object which determines the set of rules used to parse the RDFa. It defaults to XHTML+RDFa 1.1.</p> <p><b>Advanced usage note:</b> $storage optionally holds an RDF::Trine::Store object. If undef, then a new temporary store is created.</p> </dd> 
<dt>&quot;$p = RDF::RDFa::Parser-&gt;new_from_url($url, [$config], [$storage])&quot;</dt> 
 
<dt>&quot;$p = RDF::RDFa::Parser-&gt;new_from_uri($url, [$config], [$storage])&quot;</dt> 
<dd>$url is a URL to fetch and parse, or an HTTP::Response object. <p>$config optionally holds an RDF::RDFa::Parser::Config object which determines the set of rules used to parse the RDFa. The default is to determine the configuration by looking at the HTTP response Content-Type header; it's probably sensible to keep the default.</p> <p>$storage optionally holds an RDF::Trine::Store object. If undef, then a new temporary store is created.</p> <p>This function can also be called as &quot;new_from_url&quot; or &quot;new_from_uri&quot;. Same thing.</p> </dd> 
<dt>&quot;$p = RDF::RDFa::Parser-&gt;new_from_response($response, [$config], [$storage])&quot;</dt> 
<dd>$response is an &quot;HTTP::Response&quot; object. <p>Otherwise the same as &quot;new_from_url&quot;.</p> </dd>
</dl> <h3>Public Methods</h3>
<dl> 
<dt>&quot;$p-&gt;graph&quot;</dt> 
<dd>This will return an RDF::Trine::Model containing all the RDFa data found on the page. <p><b>Advanced usage note:</b> If passed a graph URI as a parameter, will return a single named graph from within the page. This feature is only useful if you're using named graphs.</p> </dd> 
<dt>&quot;$p-&gt;graphs&quot;</dt> 
<dd><b>Advanced usage only.</b> <p>Will return a hashref of all named graphs, where the graph name is a key and the value is a RDF::Trine::Model tied to a temporary storage.</p> <p>This method is only useful if you're using named graphs.</p> </dd> 
<dt>&quot;$p-&gt;opengraph([$property])&quot;</dt> 
<dd>If $property is provided, will return the value or list of values (if called in list context) for that Open Graph Protocol property. (In pure RDF terms, it returns the non-bnode objects of triples where the subject is the document base URI; and the predicate is $property, with non-URI $property strings taken as having the implicit prefix 'http://ogp.me/ns#'. There is no distinction between literal and non-literal values; literal datatypes and languages are dropped.) <p>If $property is omitted, returns a list of possible properties.</p> <p>Example:</p>  <pre>  foreach my $property (sort $p-&gt;opengraph)
  {
    print &quot;$property :\n&quot;;
    foreach my $val (sort $p-&gt;opengraph($property))
    {
      print &quot;  * $val\n&quot;;
    }
  }
    </pre> <p>See also: &lt;http://opengraphprotocol.org/&gt;.</p> </dd> 
<dt>&quot;$p-&gt;dom&quot;</dt> 
<dd>Returns the parsed XML::LibXML::Document.</dd> 
<dt>&quot;$p-&gt;uri( [$other_uri] )&quot;</dt> 
<dd>Returns the base URI of the document being parsed. This will usually be the same as the base URI provided to the constructor, but may differ if the document contains a &lt;base&gt; HTML element. <p>Optionally it may be passed a parameter - an absolute or relative URI - in which case it returns the same URI which it was passed as a parameter, but as an absolute URI, resolved relative to the document's base URI.</p> <p>This seems like two unrelated functions, but if you consider the consequence of passing a relative URI consisting of a zero-length string, it in fact makes sense.</p> </dd> 
<dt>&quot;$p-&gt;errors&quot;</dt> 
<dd>Returns a list of errors and warnings that occurred during parsing.</dd> 
<dt>&quot;$p-&gt;processor_graph&quot;</dt> 
<dd>As per &quot;$p-&gt;errors&quot; but returns data as an RDF model.</dd> 
<dt>&quot;$p-&gt;output_graph&quot;</dt> 
<dd>An alias for &quot;graph&quot;, but does not accept a parameter.</dd> 
<dt>&quot;$p-&gt;processor_and_output_graph&quot;</dt> 
<dd>Union of the above two graphs.</dd> 
<dt>&quot;$p-&gt;consume&quot;</dt> 
<dd><b>Advanced usage only.</b> <p>The document is parsed for RDFa. As of RDF::RDFa::Parser 1.09x, this is called automatically when needed; you probably don't need to touch it unless you're doing interesting things with callbacks.</p> <p>Calling &quot;$p-&gt;consume(survive =&gt; 1)&quot; will avoid crashing (e.g. when the markup provided cannot be parsed), and instead make more errors available in &quot;$p-&gt;errors&quot;.</p> </dd> 
<dt>&quot;$p-&gt;set_callbacks(\%callbacks)&quot;</dt> 
<dd><b>Advanced usage only.</b> <p>Set callback functions for the parser to call on certain events. These are only necessary if you want to do something especially unusual.</p>  <pre>  $p-&gt;set_callbacks({
    'pretriple_resource' =&gt; sub { ... } ,
    'pretriple_literal'  =&gt; sub { ... } ,
    'ontriple'           =&gt; undef ,
    'onprefix'           =&gt; \&amp;some_function ,
    });
    </pre> <p>Either of the two pretriple callbacks can be set to the string 'print' instead of a coderef. This enables built-in callbacks for printing Turtle to STDOUT.</p> <p>For details of the callback functions, see the section CALLBACKS. If used, &quot;set_callbacks&quot; must be called <i>before</i> &quot;consume&quot;. &quot;set_callbacks&quot; returns a reference to the parser object itself.</p> </dd> 
<dt>&quot;$p-&gt;element_subjects&quot;</dt> 
<dd><b>Advanced usage only.</b> <p>Gets/sets a hashref of { xpath =&gt; RDF::Trine::Node } mappings.</p> <p>This is not touched during normal RDFa parsing, only being used by the @role and @cite features where RDF resources (i.e. URIs and blank nodes) are needed to represent XML elements themselves.</p> </dd>
</dl> <h2>CALLBACKS</h2>
<p>Several callback functions are provided. These may be set using the &quot;set_callbacks&quot; function, which takes a hashref of keys pointing to coderefs. The keys are named for the event to fire the callback on.</p> <h3>ontriple</h3>
<p>This is called once a triple is ready to be added to the graph. (After the pretriple callbacks.) The parameters passed to the callback function are:</p>
<ul> <li>A reference to the &quot;RDF::RDFa::Parser&quot; object</li> <li>A hashref of relevant &quot;XML::LibXML::Element&quot; objects (subject, predicate, object, graph, current)</li> <li>An RDF::Trine::Statement object.</li>
</ul>
<p>The callback should return 1 to tell the parser to skip this triple (not add it to the graph); return 0 otherwise. The callback may modify the RDF::Trine::Statement object.</p> <h3>onprefix</h3>
<p>This is called when a new CURIE prefix is discovered. The parameters passed to the callback function are:</p>
<ul> <li>A reference to the &quot;RDF::RDFa::Parser&quot; object</li> <li>A reference to the &quot;XML::LibXML::Element&quot; being parsed</li> <li>The prefix (string, e.g. &quot;foaf&quot;)</li> <li>The expanded URI (string, e.g. &quot;http://xmlns.com/foaf/0.1/&quot;)</li>
</ul>
<p>The return value of this callback is currently ignored, but you should return 0 in case future versions of this module assign significance to the return value.</p> <h3>ontoken</h3>
<p>This is called when a CURIE or term has been expanded. The parameters are:</p>
<ul> <li>A reference to the &quot;RDF::RDFa::Parser&quot; object</li> <li>A reference to the &quot;XML::LibXML::Element&quot; being parsed</li> <li>The CURIE or token as a string (e.g. &quot;foaf:name&quot; or &quot;Stylesheet&quot;)</li> <li>The fully expanded URI</li>
</ul>
<p>The callback function must return a fully expanded URI, or if it wants the CURIE to be ignored, undef.</p> <h3>onerror</h3>
<p>This is called when an error occurs:</p>
<ul> <li>A reference to the &quot;RDF::RDFa::Parser&quot; object</li> <li>The error level (RDF::RDFa::Parser::ERR_ERROR or RDF::RDFa::Parser::ERR_WARNING)</li> <li>An error code</li> <li>An error message</li> <li>A hash of other information</li>
</ul>
<p>The return value of this callback is currently ignored, but you should return 0 in case future versions of this module assign significance to the return value.</p>
<p>If you do not define an onerror callback, then errors will be output via STDERR and warnings will be silent. Either way, you can retrieve errors after parsing using the &quot;errors&quot; method.</p> <h3>pretriple_resource</h3>
<p><b>This callback is deprecated - use ontriple instead.</b></p>
<p>This is called when a triple has been found, but before preparing the triple for adding to the model. It is only called for triples with a non-literal object value.</p>
<p>The parameters passed to the callback function are:</p>
<ul> <li>A reference to the &quot;RDF::RDFa::Parser&quot; object</li> <li>A reference to the &quot;XML::LibXML::Element&quot; being parsed</li> <li>Subject URI or bnode (string)</li> <li>Predicate URI (string)</li> <li>Object URI or bnode (string)</li> <li>Graph URI or bnode (string or undef)</li>
</ul>
<p>The callback should return 1 to tell the parser to skip this triple (not add it to the graph); return 0 otherwise.</p> <h3>pretriple_literal</h3>
<p><b>This callback is deprecated - use ontriple instead.</b></p>
<p>This is the equivalent of pretriple_resource, but is only called for triples with a literal object value.</p>
<p>The parameters passed to the callback function are:</p>
<ul> <li>A reference to the &quot;RDF::RDFa::Parser&quot; object</li> <li>A reference to the &quot;XML::LibXML::Element&quot; being parsed</li> <li>Subject URI or bnode (string)</li> <li>Predicate URI (string)</li> <li>Object literal (string)</li> <li>Datatype URI (string or undef)</li> <li>Language (string or undef)</li> <li>Graph URI or bnode (string or undef)</li>
</ul>
<p>Beware: sometimes both a datatype <i>and</i> a language will be passed. This goes beyond the normal RDF data model.)</p>
<p>The callback should return 1 to tell the parser to skip this triple (not add it to the graph); return 0 otherwise.</p> <h2>FEATURES</h2>
<p>Most features are configurable using RDF::RDFa::Parser::Config.</p> <h3>RDFa Versions</h3>
<p>RDF::RDFa::Parser supports RDFa versions 1.0 and 1.1.</p>
<p>1.1 is currently a moving target; support is experimental.</p>
<p>1.1 is the default, but this can be configured using RDF::RDFa::Parser::Config.</p> <h3>Host Languages</h3>
<p>RDF::RDFa::Parser supports various different RDFa host languages:</p>
<ul> <li><b>XHTML</b> <p>As per the XHTML+RDFa 1.0 and XHTML+RDFa 1.1 specifications.</p> </li> <li><b>HTML 4</b> <p>Uses an HTML5 (sic) parser; uses @lang instead of @xml:lang; keeps prefixes and terms case-insensitive; recognises the @rel relations defined in the HTML 4 specification. Otherwise the same as XHTML.</p> </li> <li><b>HTML5</b> <p>Uses an HTML5 parser; uses @lang as well as @xml:lang; keeps prefixes and terms case-insensitive; recognises the @rel relations defined in the HTML5 draft specification. Otherwise the same as XHTML.</p> </li> <li><b>XML</b> <p>This is implemented as per the RDFa Core 1.1 specification. There is also support for &quot;RDFa Core 1.0&quot;, for which no specification exists, but has been reverse-engineered by applying the differences between XHTML+RDFa 1.1 and RDFa Core 1.1 to the XHTML+RDFa 1.0 specification.</p> <p>Embedded chunks of RDF/XML within XML are supported.</p> </li> <li><b>SVG</b> <p>For now, a synonym for XML.</p> </li> <li><b>Atom</b> <p>The &lt;feed&gt; and &lt;entry&gt; elements are treated specially, setting a new subject; IANA-registered rel keywords are recognised.</p> <p>By passing &quot;atom_parser=&gt;1&quot; as a Config option, you can also handle Atom's native semantics. (Uses XML::Atom::OWL. If this module is not installed, this option is silently ignored.)</p> <p>Otherwise, the same as XML.</p> </li> <li><b>DataRSS</b> <p>Defines some default prefixes. Otherwise, the same as Atom.</p> </li> <li><b>OpenDocument XML</b> <p>That is, XML content formatted along the lines of 'content.xml' in OpenDocument files.</p> <p>Supports OpenDocument bookmarked ranges used as typed or plain object literals (though not XML literals); expects RDFa attributes in the XHTML namespace instead of in no namespace. Otherwise, the same as XML.</p> </li> <li><b>OpenDocument</b> <p>That is, a ZIP file containing OpenDocument XML files. RDF::RDFa::Parser will do all the unzipping and combining for you, so you don't have to. The unregistered &quot;jar:&quot; URI scheme is used to refer to files within the ZIP.</p> </li>
</ul> <h3>Embedded RDF/XML</h3>
<p>Though a rarely used feature, XHTML allows other XML markup languages to be directly embedded into it. In particular, chunks of RDF/XML can be included in XHTML. While this is not common in XHTML, it's seen quite often in SVG and other XML markup languages.</p>
<p>When RDF::RDFa::Parser encounters a chunk of RDF/XML in a document it's parsing (i.e. an element called 'RDF' with namespace 'http://www.w3.org/1999/02/22-rdf-syntax-ns#'), there are three different courses of action it can take:</p>
<dl> 
<dt>0. Continue straight through it.</dt> 
<dd>This is the behaviour that XHTML+RDFa seems to suggest is the right option. It should mostly not do any harm: triples encoded in RDF/XML will be generally ignored (though the chunk itself could theoretically end up as part of an XML literal). It will waste a bit of time though.</dd> 
<dt>1. Parse the RDF/XML.</dt> 
<dd>The parser will parse the RDF/XML properly. If named graphs are enabled, any triples will be added to a separate graph. This is the behaviour that SVG Tiny 1.2 seems to suggest is the correct thing to do.</dd> 
<dt>2. Skip the chunk.</dt> 
<dd>This will skip over the RDF element entirely, and thus save you a bit of time.</dd>
</dl>
<p>You can decide which path to take by setting the 'embedded_rdfxml' Config option. For HTML and XHTML, you probably want to set embedded_rdfxml to '0' (the default) or '2' (a little faster). For other XML markup languages (e.g. SVG or Atom), then you probably want to set it to '1'.</p>
<p>(There's also an option '3' which controls how embedded RDF/XML interacts with named graphs, but this is only really intended for internal use, parsing OpenDocument.)</p> <h3>Named Graphs</h3>
<p>The parser has support for named graphs within a single RDFa document. To switch this on, use the 'graph' Config option.</p>
<p>See also &lt;http://buzzword.org.uk/2009/rdfa4/spec&gt;.</p>
<p>The name of the attribute which indicates graph URIs is by default 'graph', but can be changed using the 'graph_attr' Config option. This option accepts Clark Notation to specify a namespaced attribute. By default, the attribute value is interpreted as like the 'about' attribute (i.e. CURIEs, URIs, etc), but if you set the 'graph_type' Config option to 'id', it will be treated as setting a fragment identifier (like the 'id' attribute).</p>
<p>The 'graph_default' Config option allows you to set the default graph URI/bnode identifier.</p>
<p>Once you're using named graphs, the &quot;graphs&quot; method becomes useful: it returns a hashref of { graph_uri =&gt; trine_model } pairs. The optional parameter to the &quot;graph&quot; method also becomes useful.</p>
<p>OpenDocument (ZIP) host language support makes internal use of named graphs, so if you're parsing OpenDocument, tinker with the graph Config options at your own risk!</p> <h3>Auto Config</h3>
<p>RDF::RDFa::Parser has a lot of different Config options to play with. Sometimes it might be useful to allow the page being parsed to control some of these options. If you switch on the 'auto_config' Config option, pages can do this.</p>
<p>A page can set options using a specially crafted &lt;meta&gt; tag:</p>

<pre>  &lt;meta name=&quot;http://search.cpan.org/dist/RDF-RDFa-Parser/#auto_config&quot;
     content=&quot;xhtml_lang=1&amp;amp;xml_lang=0&quot; /&gt;
</pre>
<p>Note that the &quot;content&quot; attribute is an application/x-www-form-urlencoded string (which must then be HTML-escaped of course). Semicolons may be used instead of ampersands, as these tend to look nicer:</p>

<pre>  &lt;meta name=&quot;http://search.cpan.org/dist/RDF-RDFa-Parser/#auto_config&quot;
     content=&quot;xhtml_lang=1;xml_lang=0&quot; /&gt;
</pre>
<p>It's possible to use auto config outside XHTML (e.g. in Atom or SVG) using namespaces:</p>

<pre>  &lt;xhtml:meta xmlns:xhtml=&quot;http://www.w3.org/1999/xhtml&quot;
     name=&quot;http://search.cpan.org/dist/RDF-RDFa-Parser/#auto_config&quot;
     content=&quot;xhtml_lang=0;xml_base=2;atom_elements=1&quot; /&gt;
</pre>
<p>Any Config option may be given using auto config, except 'use_rtnlx', 'dom_parser', and of course 'auto_config' itself.</p> <h3>Profiles</h3>
<p>Support for Profiles (an experimental RDFa 1.1 feature) was added in version 1.09_00, but dropped after version 1.096, because the feature was removed from draft specs.</p> <h2>BUGS</h2>
<p>RDF::RDFa::Parser 0.21 passed all approved tests in the XHTML+RDFa test suite at the time of its release.</p>
<p>RDF::RDFa::Parser 0.22 (used in conjunction with HTML::HTML5::Parser 0.01 and HTML::HTML5::Sanity 0.01) additionally passes all approved tests in the HTML4+RDFa and HTML5+RDFa test suites at the time of its release; except test cases 0113 and 0121, which the author of this module believes mandate incorrect HTML parsing.</p>
<p>RDF::RDFa::Parser 1.096_01 passes all approved tests on the default graph (not the processor graph) in the RDFa 1.1 test suite for language versions 1.0 and host languages xhtml1, html4 and html5, with the following exceptions which are skipped:</p>
<ul> <li><b>0140</b> - wilful violation, pending proof that the test is backed up by the spec.</li> <li><b>0198</b> - an XML canonicalisation test that may be dropped in the future.</li> <li><b>0212</b> - wilful violation, as passing this test would require regressing on the old RDFa 1.0 test suite.</li> <li><b>0251</b> to <b>0256</b> pass with RDFa 1.1 and are skipped in RDFa 1.0 because they use RDFa-1.1-specific syntax.</li> <li><b>0256</b> is additionally skipped in HTML4 mode, as the author believes xml:lang should be ignored in HTML versions prior to HTML5.</li> <li><b>0303</b> - wilful violation, as this feature is simply awful.</li>
</ul>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p>
<p>Common gotchas:</p>
<dl> 
<dt>•</dt> 
<dd>Are you using the XML catalogue? <p>RDF::RDFa::Parser maintains a locally cached version of the XHTML+RDFa DTD. This will normally be within your Perl module directory, in a subdirectory named &quot;auto/share/dist/RDF-RDFa-Parser/catalogue/&quot;. If this is missing, the parser should still work, but will be very slow.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>RDF::TrineX::Parser::RDFa provides a saner interface for this module.</p>
<p>RDF::RDFa::Parser::Config.</p>
<p>XML::LibXML, RDF::Trine, HTML::HTML5::Parser, HTML::HTML5::Sanity, RDF::RDFa::Generator, RDF::RDFa::Linter.</p>
<p>&lt;http://www.perlrdf.org/&gt;, &lt;http://rdfa.info&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Kjetil Kjernsmo &lt;kjetilk@cpan.org&gt; wrote much of the stuff for building RDF::Trine models. Neubert Joachim taught me to use XML catalogues, which massively speeds up parsing of XHTML files that have DTDs.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
