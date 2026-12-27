---
title: "XML::LibXML::RegExp(3)"
name: "xml-libxml-regexp"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-regexp/"
description: "XML::LibXML::RegExp – XML::LibXML::RegExp - interface to libxml2 regular expressions"
---

<p>XML::LibXML::RegExp – XML::LibXML::RegExp - interface to libxml2 regular expressions</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::LibXML;
  my $compiled_re = XML::LibXML::RegExp-&gt;new('[0-9]{5}(-[0-9]{4})?');
  if ($compiled_re-&gt;isDeterministic()) { ... }
  if ($compiled_re-&gt;matches($string)) { ... }
  $compiled_re = XML::LibXML::RegExp-&gt;new( $regexp_str );
  $bool = $compiled_re-&gt;matches($string);
  $bool = $compiled_re-&gt;isDeterministic();</code></pre><h2>DESCRIPTION</h2>
<p>This is a perl interface to libxml2's implementation of regular expressions, which are used e.g. for validation of XML Schema simple types (pattern facet).</p>
<dl> 
<dt><b>new()</b></dt> 
<dd> <pre>  $compiled_re = XML::LibXML::RegExp-&gt;new( $regexp_str );
    </pre> <p>The constructor takes a string containing a regular expression and returns a compiled regexp object.</p> </dd> 
<dt>matches($string)</dt> 
<dd> <pre>  $bool = $compiled_re-&gt;matches($string);
    </pre> <p>Given a string value, returns a true value if the value is matched by the compiled regular expression.</p> </dd> 
<dt><b>isDeterministic()</b></dt> 
<dd> <pre>  $bool = $compiled_re-&gt;isDeterministic();
    </pre> <p>Returns a true value if the regular expression is deterministic; returns false otherwise. (See the definition of determinism in the XML spec (&lt;http://www.w3.org/TR/REC-xml/#determinism&gt;))</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Matt Sergeant, Christian Glahn, Petr Pajas</p> <h2>VERSION</h2>
<p>2.0207</p> <h2>COPYRIGHT</h2>
<p>2001-2007, AxKit.com Ltd.</p>
<p>2002-2006, Christian Glahn.</p>
<p>2006-2009, Petr Pajas.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
