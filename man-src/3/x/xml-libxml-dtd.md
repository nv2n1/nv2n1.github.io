---
title: "XML::LibXML::Dtd(3)"
name: "xml-libxml-dtd"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-dtd/"
description: "XML::LibXML::Dtd – XML::LibXML DTD Handling"
---

<p>XML::LibXML::Dtd – XML::LibXML DTD Handling</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::LibXML;
  $dtd = XML::LibXML::Dtd-&gt;new($public_id, $system_id);
  $dtd = XML::LibXML::Dtd-&gt;parse_string($dtd_str);
  $publicId = $dtd-&gt;getName();
  $publicId = $dtd-&gt;publicId();
  $systemId = $dtd-&gt;systemId();</code></pre><h2>DESCRIPTION</h2>
<p>This class holds a DTD. You may parse a DTD from either a string, or from an external SYSTEM identifier.</p>
<p>No support is available as yet for parsing from a filehandle.</p>
<p>XML::LibXML::Dtd is a sub-class of XML::LibXML::Node, so all the methods available to nodes (particularly <b>toString()</b>) are available to Dtd objects.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>  $dtd = XML::LibXML::Dtd-&gt;new($public_id, $system_id);
    </pre> <p>Parse a DTD from the system identifier, and return a DTD object that you can pass to $doc-&gt;<b>is_valid()</b> or $doc-&gt;<b>validate()</b>.</p>  <pre>  my $dtd = XML::LibXML::Dtd-&gt;new(
                        &quot;SOME // Public / ID / 1.0&quot;,
                        &quot;test.dtd&quot;
                                  );
   my $doc = XML::LibXML-&gt;new-&gt;parse_file(&quot;test.xml&quot;);
   $doc-&gt;validate($dtd);
    </pre> </dd> 
<dt>parse_string</dt> 
<dd> <pre>  $dtd = XML::LibXML::Dtd-&gt;parse_string($dtd_str);
    </pre> <p>The same as <b>new()</b> above, except you can parse a DTD from a string. Note that parsing from string may fail if the DTD contains external parametric-entity references with relative URLs.</p> </dd> 
<dt>getName</dt> 
<dd> <pre>  $publicId = $dtd-&gt;getName();
    </pre> <p>Returns the name of DTD; i.e., the name immediately following the DOCTYPE keyword.</p> </dd> 
<dt>publicId</dt> 
<dd> <pre>  $publicId = $dtd-&gt;publicId();
    </pre> <p>Returns the public identifier of the external subset.</p> </dd> 
<dt>systemId</dt> 
<dd> <pre>  $systemId = $dtd-&gt;systemId();
    </pre> <p>Returns the system identifier of the external subset.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Matt Sergeant, Christian Glahn, Petr Pajas</p> <h2>VERSION</h2>
<p>2.0207</p> <h2>COPYRIGHT</h2>
<p>2001-2007, AxKit.com Ltd.</p>
<p>2002-2006, Christian Glahn.</p>
<p>2006-2009, Petr Pajas.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
