---
title: "RDF::Redland::Parser(3)"
name: "rdf-redland-parser"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-redland-parser/"
description: "RDF::Redland::Parser – Redland RDF Syntax Parsers Class"
---

<p>RDF::Redland::Parser – Redland RDF Syntax Parsers Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Redland;
  ...
  my $parser=new RDF::Redland::Parser("rdfxml");
  my $parser2=new RDF::Redland::Parser(undef, "application/rdf+xml);
  # Return as an RDF::Redland::Stream
  my $stream=$parser-&gt;parse_as_stream($source_uri, $base_uri);
  
  # Store in an RDF::Redland::Model
  $parser-&gt;parse_into_model($source_uri, $base_uri, $model);</code></pre><h2>DESCRIPTION</h2>
<p>This class represents parsers of various syntaxes that can deliver a RDF model either as a RDF::Redland::Stream of RDF::Redland::Statement objects or directly into an RDF::Redland::Model object.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>new [NAME [MIME_TYPE [URI]]]</dt> 
<dd>Create a new RDF::Redland::Parser object for a syntax parser named <i>NAME</i>, with MIME Type <i>MIME_TYPE</i> and/or URI <i>URI</i>. Any field can be undef or omitted; if all are omitted, a parser that provides MIME Type application/rdf+xml will be requested.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>parse_as_stream SOURCE_URI BASE_URI</dt> 
<dd>Parse the syntax at the RDF::Redland::URI <i>SOURCE_URI</i> with optional base RDF::Redland::URI <i>BASE_URI</i>. If the base URI is given then the content is parsed as if it was at the base URI rather than the source URI. <p>Returns an RDF::Redland::Stream of RDF::Redland::Statement objects or undef on failure.</p> </dd> 
<dt>parse_into_model SOURCE_URI BASE_URI MODEL [HANDLER]</dt> 
<dd>Parse the syntax at the RDF::Redland::URI <i>SOURCE_URI</i> with optional base RDF::Redland::URI <i>BASE_URI</i> into RDF::Redland::Model <i>MODEL</i>. If the base URI is given then the content is parsed as if it was at the base URI rather than the source URI. <p>If the optional <i>HANDLER</i> is given, it is a reference to a sub with the signature <br/> sub handler($$$$$$$$$) { <br/> my($code, $level, $facility, $message, $line, $column, $byte, $file, $uri)=@_; <br/> ... <br/> } that receives errors in parsing.</p> </dd> 
<dt>parse_string_as_stream STRING BASE_URI</dt> 
<dd>Parse the syntax in <i>STRING</i> with required base RDF::Redland::URI <i>BASE_URI</i>. <p>Returns an RDF::Redland::Stream of RDF::Redland::Statement objects or undef on failure.</p> </dd> 
<dt>parse_string_into_model STRING BASE_URI MODEL [HANDLER]</dt> 
<dd>Parse the syntax in <i>STRING</i> with required base RDF::Redland::URI <i>BASE_URI</i> into RDF::Redfland::Model <i>MODEL</i>. <p>If the optional <i>HANDLER</i> is given, it is a reference to a sub with the signature <br/> sub handler($$$$$$$$$) { <br/> my($code, $level, $facility, $message, $line, $column, $byte, $file, $uri)=@_; <br/> ... <br/> } that receives errors in parsing.</p> </dd> 
<dt>feature URI [VALUE]</dt> 
<dd>Get/set a parser feature. The feature is named via RDF::Redland::URI <i>URI</i> and the value is a RDF::Redland::Node. If <i>VALUE</i> is given, the feature is set to that value, otherwise the current value is returned.</dd> 
<dt>namespaces_seen</dt> 
<dd>Get the set of namespace declarations seen during parsing as a hash of key:prefix string (may be ''), value: RDF::Redland::URI objects.</dd>
</dl> <h2>SEE ALSO</h2>
<p>RDF::Redland::URI</p> <h2>AUTHOR</h2>
<p>Dave Beckett - http://www.dajobe.org/</p>
