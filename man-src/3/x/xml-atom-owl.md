---
title: "XML::Atom::OWL(3)"
name: "xml-atom-owl"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-atom-owl/"
description: "XML::Atom::OWL – parse an Atom file into RDF"
---

<p>XML::Atom::OWL – parse an Atom file into RDF</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::Atom::OWL;
 
 $parser = XML::Atom::OWL-&gt;new($xml, $baseuri);
 $graph  = $parser-&gt;graph;</code></pre><h2>DESCRIPTION</h2>
<p>This has a pretty similar interface to RDF::RDFa::Parser.</p> <h3>Constructor</h3>
<dl> 
<dt>&quot;new($xml, $baseuri, \%options, $storage)&quot;</dt> 
<dd>This method creates a new XML::Atom::OWL object and returns it. <p>The $xml variable may contain an XML (Atom) string, or an XML::LibXML::Document object. If a string, the document is parsed using XML::LibXML, which will throw an exception if it is not well-formed. XML::Atom::OWL does not catch the exception.</p> <p>The base URI is used to resolve relative URIs found in the document.</p> <p>Currently only one option is defined, 'no_fetch_content_src', a boolean indicating whether &lt;content src&gt; URLs should be automatically fetched and added to the model as if inline content had been provided. They are fetched by default, but it's pretty rare for feeds to include this attribute.</p> <p>$storage is an RDF::Trine::Storage object. If undef, then a new temporary store is created.</p> </dd>
</dl> <h3>Public Methods</h3>
<dl> 
<dt>&quot;uri&quot;</dt> 
<dd>Returns the base URI of the document being parsed. This will usually be the same as the base URI provided to the constructor. <p>Optionally it may be passed a parameter - an absolute or relative URI - in which case it returns the same URI which it was passed as a parameter, but as an absolute URI, resolved relative to the document's base URI.</p> <p>This seems like two unrelated functions, but if you consider the consequence of passing a relative URI consisting of a zero-length string, it in fact makes sense.</p> </dd> 
<dt>&quot;dom&quot;</dt> 
<dd>Returns the parsed XML::LibXML::Document.</dd> 
<dt>&quot;graph&quot;</dt> 
<dd>This method will return an RDF::Trine::Model object with all statements of the full graph. <p>This method automatically calls &quot;consume&quot;.</p> </dd> 
<dt>&quot;root_identifier&quot;</dt> 
<dd>Returns the blank node or URI for the root element of the Atom document as an RDF::Trine::Node <p>Calls &quot;consume&quot; automatically.</p> </dd> 
<dt>set_callbacks(\%callbacks)</dt> 
<dd>Set callback functions for the parser to call on certain events. These are only necessary if you want to do something especially unusual.  <pre>  $p-&gt;set_callbacks({
    'pretriple_resource' =&gt; sub { ... } ,
    'pretriple_literal'  =&gt; sub { ... } ,
    'ontriple'           =&gt; undef ,
    });
    </pre> <p>For details of the callback functions, see the section CALLBACKS. &quot;set_callbacks&quot; must be used <i>before</i> &quot;consume&quot;. &quot;set_callbacks&quot; itself returns a reference to the parser object itself.</p> </dd> 
<dt>&quot;consume&quot;</dt> 
<dd>The document is parsed. Triples extracted from the document are passed to the callbacks as each one is found; triples are made available in the model returned by the &quot;graph&quot; method. <p>This function returns the parser object itself, making it easy to abbreviate several of XML::Atom::OWL's functions:</p>  <pre>  my $iterator = XML::Atom::OWL-&gt;new(undef, $uri)
                 -&gt;consume-&gt;graph-&gt;as_stream;
    </pre> <p>You probably only need to call this explicitly if you're using callbacks.</p> </dd>
</dl> <h2>CALLBACKS</h2>
<p>Several callback functions are provided. These may be set using the &quot;set_callbacks&quot; function, which taskes a hashref of keys pointing to coderefs. The keys are named for the event to fire the callback on.</p> <h3>pretriple_resource</h3>
<p>This is called when a triple has been found, but before preparing the triple for adding to the model. It is only called for triples with a non-literal object value.</p>
<p>The parameters passed to the callback function are:</p>
<ul> <li>A reference to the &quot;XML::Atom::OWL&quot; object</li> <li>A reference to the &quot;XML::LibXML::Element&quot; being parsed</li> <li>Subject URI or bnode (string)</li> <li>Predicate URI (string)</li> <li>Object URI or bnode (string)</li> <li>Graph URI or bnode (string or undef)</li>
</ul>
<p>The callback should return 1 to tell the parser to skip this triple (not add it to the graph); return 0 otherwise.</p> <h3>pretriple_literal</h3>
<p>This is the equivalent of pretriple_resource, but is only called for triples with a literal object value.</p>
<p>The parameters passed to the callback function are:</p>
<ul> <li>A reference to the &quot;XML::Atom::OWL&quot; object</li> <li>A reference to the &quot;XML::LibXML::Element&quot; being parsed</li> <li>Subject URI or bnode (string)</li> <li>Predicate URI (string)</li> <li>Object literal (string)</li> <li>Datatype URI (string or undef)</li> <li>Language (string or undef)</li> <li>Graph URI or bnode (string or undef)</li>
</ul>
<p>Beware: sometimes both a datatype <i>and</i> a language will be passed. This goes beyond the normal RDF data model.)</p>
<p>The callback should return 1 to tell the parser to skip this triple (not add it to the graph); return 0 otherwise.</p> <h3>ontriple</h3>
<p>This is called once a triple is ready to be added to the graph. (After the pretriple callbacks.) The parameters passed to the callback function are:</p>
<ul> <li>A reference to the &quot;XML::Atom::OWL&quot; object</li> <li>A reference to the &quot;XML::LibXML::Element&quot; being parsed</li> <li>An RDF::Trine::Statement object.</li>
</ul>
<p>The callback should return 1 to tell the parser to skip this triple (not add it to the graph); return 0 otherwise. The callback may modify the RDF::Trine::Statement object.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>RDF::Trine, XML::Atom::FromOWL.</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2010-2011 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
