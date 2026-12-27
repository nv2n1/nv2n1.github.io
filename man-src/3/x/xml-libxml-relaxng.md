---
title: "XML::LibXML::RelaxNG(3)"
name: "xml-libxml-relaxng"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-relaxng/"
description: "XML::LibXML::RelaxNG – RelaxNG Schema Validation"
---

<p>XML::LibXML::RelaxNG – RelaxNG Schema Validation</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::LibXML;
  $doc = XML::LibXML-&gt;new-&gt;parse_file($url);
  $rngschema = XML::LibXML::RelaxNG-&gt;new( location =&gt; $filename_or_url, no_network =&gt; 1 );
  $rngschema = XML::LibXML::RelaxNG-&gt;new( string =&gt; $xmlschemastring, no_network =&gt; 1 );
  $rngschema = XML::LibXML::RelaxNG-&gt;new( DOM =&gt; $doc, no_network =&gt; 1 );
  eval { $rngschema-&gt;validate( $doc ); };</code></pre><h2>DESCRIPTION</h2>
<p>The XML::LibXML::RelaxNG class is a tiny frontend to libxml2's RelaxNG implementation. Currently it supports only schema parsing and document validation.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>  $rngschema = XML::LibXML::RelaxNG-&gt;new( location =&gt; $filename_or_url, no_network =&gt; 1 );
  $rngschema = XML::LibXML::RelaxNG-&gt;new( string =&gt; $xmlschemastring, no_network =&gt; 1 );
  $rngschema = XML::LibXML::RelaxNG-&gt;new( DOM =&gt; $doc, no_network =&gt; 1 );
    </pre> <p>The constructor of XML::LibXML::RelaxNG needs to be called with list of parameters. At least location, string or DOM parameter is required to specify source of schema. Optional parameter no_network set to 1 cause that parser would not access network and optional parameter recover set 1 cause that parser would not call <b>die()</b> on errors.</p> <p>It is important, that each schema only have a single source.</p> <p>The location parameter allows one to parse a schema from the filesystem or a (non-HTTPS) URL.</p> <p>The string parameter will parse the schema from the given XML string.</p> <p>The DOM parameter allows one to parse the schema from a pre-parsed XML::LibXML::Document.</p> <p>Note that the constructor will <b>die()</b> if the schema does not meed the constraints of the RelaxNG specification.</p> </dd> 
<dt>validate</dt> 
<dd> <pre>  eval { $rngschema-&gt;validate( $doc ); };
    </pre> <p>This function allows one to validate a (parsed) document against the given RelaxNG schema. The argument of this function should be an XML::LibXML::Document object. If this function succeeds, it will return 0, otherwise it will <b>die()</b> and report the errors found. Because of this <b>validate()</b> should be always evaluated.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Matt Sergeant, Christian Glahn, Petr Pajas</p> <h2>VERSION</h2>
<p>2.0207</p> <h2>COPYRIGHT</h2>
<p>2001-2007, AxKit.com Ltd.</p>
<p>2002-2006, Christian Glahn.</p>
<p>2006-2009, Petr Pajas.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
