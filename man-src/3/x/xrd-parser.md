---
title: "XRD::Parser(3)"
name: "xrd-parser"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xrd-parser/"
description: "XRD::Parser – parse XRD and host-meta files into RDF::Trine models"
---

<p>XRD::Parser – parse XRD and host-meta files into RDF::Trine models</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Query;
  use XRD::Parser;
  
  my $parser = XRD::Parser-&gt;new(undef, "http://example.com/foo.xrd");
  my $results = RDF::Query-&gt;new(
    "SELECT * WHERE {?who &lt;http://spec.example.net/auth/1.0&gt; ?auth.}")
    -&gt;execute($parser-&gt;graph);
        
  while (my $result = $results-&gt;next)
  {
    print $result-&gt;{'auth'}-&gt;uri . "\n";
  }</code></pre><p>or maybe:</p><pre><code>  my $data = XRD::Parser-&gt;hostmeta('gmail.com')
                          -&gt;graph
                            -&gt;as_hashref;</code></pre><h2>DESCRIPTION</h2>
<p>While XRD has a rather different history, it turns out it can mostly be thought of as a serialisation format for a limited subset of RDF.</p>
<p>This package ignores the order of &lt;Link&gt; elements, as RDF is a graph format with no concept of statements coming in an &quot;order&quot;. The XRD spec says that grokking the order of &lt;Link&gt; elements is only a SHOULD. That said, if you're concerned about the order of &lt;Link&gt; elements, the callback routines allowed by this package may be of use.</p>
<p>This package aims to be roughly compatible with RDF::RDFa::Parser's interface.</p> <h3>Constructors</h3>
<dl> 
<dt>&quot;$p = XRD::Parser-&gt;new($content, $uri, [\%options], [$store])&quot;</dt> 
<dd>This method creates a new XRD::Parser object and returns it. <p>The $content variable may contain an XML string, or a XML::LibXML::Document. If a string, the document is parsed using XML::LibXML::Parser, which may throw an exception. XRD::Parser does not catch the exception.</p> <p>$uri the base URI of the content; it is used to resolve any relative URIs found in the XRD document.</p> <p>Options [default in brackets]:</p> </dd>
</dl> <ul> <li><b>default_subject</b> - If no &lt;Subject&gt; element. [undef]</li> <li><b>link_prop</b> - How to handle &lt;Property&gt; in &lt;Link&gt;? 0=skip, 1=reify, 2=subproperty, 3=both. [0]</li> <li><b>loose_mime</b> - Accept text/plain, text/html and application/octet-stream media types. [0]</li> <li><b>tdb_service</b> - Use thing-described-by.org when possible. [0]</li>
</ul> <p>$storage is an RDF::Trine::Storage object. If undef, then a new temporary store is created.</p> <dl> 
<dt>&quot;$p = XRD::Parser-&gt;new_from_url($url, [\%options], [$storage])&quot;</dt> 
<dd>$url is a URL to fetch and parse. <p>This function can also be called as &quot;new_from_uri&quot;. Same thing.</p> </dd> 
<dt>&quot;$p = XRD::Parser-&gt;hostmeta($uri)&quot;</dt> 
<dd>This method creates a new XRD::Parser object and returns it. <p>The parameter may be a URI (from which the hostname will be extracted) or just a bare host name (e.g. &quot;example.com&quot;). The resource &quot;/.well-known/host-meta&quot; will then be fetched from that host using an appropriate HTTP Accept header, and the parser object returned.</p> </dd>
</dl> <h3>Public Methods</h3>
<dl> 
<dt>&quot;$p-&gt;uri($uri)&quot;</dt> 
<dd>Returns the base URI of the document being parsed. This will usually be the same as the base URI provided to the constructor. <p>Optionally it may be passed a parameter - an absolute or relative URI - in which case it returns the same URI which it was passed as a parameter, but as an absolute URI, resolved relative to the document's base URI.</p> <p>This seems like two unrelated functions, but if you consider the consequence of passing a relative URI consisting of a zero-length string, it in fact makes sense.</p> </dd> 
<dt>&quot;$p-&gt;dom&quot;</dt> 
<dd>Returns the parsed XML::LibXML::Document.</dd> 
<dt>&quot;$p-&gt;graph&quot;</dt> 
<dd>This method will return an RDF::Trine::Model object with all statements of the full graph. <p>This method will automatically call &quot;consume&quot; first, if it has not already been called.</p> </dd> 
<dt>$p-&gt;set_callbacks(\%callbacks)</dt> 
<dd>Set callback functions for the parser to call on certain events. These are only necessary if you want to do something especially unusual.  <pre>  $p-&gt;set_callbacks({
    'pretriple_resource' =&gt; sub { ... } ,
    'pretriple_literal'  =&gt; sub { ... } ,
    'ontriple'           =&gt; undef ,
    });
    </pre> <p>Either of the two pretriple callbacks can be set to the string 'print' instead of a coderef. This enables built-in callbacks for printing Turtle to STDOUT.</p> <p>For details of the callback functions, see the section CALLBACKS. &quot;set_callbacks&quot; must be used <i>before</i> &quot;consume&quot;. &quot;set_callbacks&quot; itself returns a reference to the parser object itself.</p> <p><i>NOTE:</i> the behaviour of this function was changed in version 0.05.</p> </dd> 
<dt>&quot;$p-&gt;consume&quot;</dt> 
<dd>This method processes the input DOM and sends the resulting triples to the callback functions (if any). <p>It called again, does nothing.</p> <p>Returns the parser object itself.</p> </dd>
</dl> <h3>Utility Functions</h3>
<dl> 
<dt>&quot;$host_uri = XRD::Parser::host_uri($uri)&quot;</dt> 
<dd>Returns a URI representing the host. These crop up often in graphs gleaned from host-meta files. <p>$uri can be an absolute URI like 'http://example.net/foo#bar' or a host name like 'example.com'.</p> </dd> 
<dt>&quot;$uri = XRD::Parser::template_uri($relationship_uri)&quot;</dt> 
<dd>Returns a URI representing not a normal relationship, but the relationship between a host and a template URI literal.</dd> 
<dt>&quot;$hostmeta_uri = XRD::Parser::hostmeta_location($host)&quot;</dt> 
<dd>The parameter may be a URI (from which the hostname will be extracted) or just a bare host name (e.g. &quot;example.com&quot;). The location for a host-meta file relevant to the host of that URI will be calculated. <p>If called in list context, returns an 'https' URI and an 'http' URI as a list.</p> </dd>
</dl> <h2>CALLBACKS</h2>
<p>Several callback functions are provided. These may be set using the &quot;set_callbacks&quot; function, which taskes a hashref of keys pointing to coderefs. The keys are named for the event to fire the callback on.</p> <h3>pretriple_resource</h3>
<p>This is called when a triple has been found, but before preparing the triple for adding to the model. It is only called for triples with a non-literal object value.</p>
<p>The parameters passed to the callback function are:</p>
<ul> <li>A reference to the &quot;XRD::Parser&quot; object</li> <li>A reference to the &quot;XML::LibXML::Element&quot; being parsed</li> <li>Subject URI or bnode (string)</li> <li>Predicate URI (string)</li> <li>Object URI or bnode (string)</li>
</ul>
<p>The callback should return 1 to tell the parser to skip this triple (not add it to the graph); return 0 otherwise.</p> <h3>pretriple_literal</h3>
<p>This is the equivalent of pretriple_resource, but is only called for triples with a literal object value.</p>
<p>The parameters passed to the callback function are:</p>
<ul> <li>A reference to the &quot;XRD::Parser&quot; object</li> <li>A reference to the &quot;XML::LibXML::Element&quot; being parsed</li> <li>Subject URI or bnode (string)</li> <li>Predicate URI (string)</li> <li>Object literal (string)</li> <li>Datatype URI (string or undef)</li> <li>Language (string or undef)</li>
</ul>
<p>The callback should return 1 to tell the parser to skip this triple (not add it to the graph); return 0 otherwise.</p> <h3>ontriple</h3>
<p>This is called once a triple is ready to be added to the graph. (After the pretriple callbacks.) The parameters passed to the callback function are:</p>
<ul> <li>A reference to the &quot;XRD::Parser&quot; object</li> <li>A reference to the &quot;XML::LibXML::Element&quot; being parsed</li> <li>An RDF::Trine::Statement object.</li>
</ul>
<p>The callback should return 1 to tell the parser to skip this triple (not add it to the graph); return 0 otherwise. The callback may modify the RDF::Trine::Statement object.</p> <h2>WHY RDF?</h2>
<p>It abstracts away the structure of the XRD file, exposing just the meaning of its contents. Two XRD files with the same meaning should end up producing more or less the same RDF data, even if they differ significantly at the syntactic level.</p>
<p>If you care about the syntax of an XRD file, then use XML::LibXML.</p> <h2>SEE ALSO</h2>
<p>RDF::Trine, RDF::Query, RDF::RDFa::Parser.</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster, &lt;tobyink@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2009-2012 by Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
