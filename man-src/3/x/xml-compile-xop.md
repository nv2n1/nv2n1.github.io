---
title: "XML::Compile::XOP(3)"
name: "xml-compile-xop"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-xop/"
description: "XML::Compile::XOP – MTOM and XOP handler"
---

<p>XML::Compile::XOP – MTOM and XOP handler</p> <h2>SYNOPSIS</h2>
<pre><code>  # by default, XML::Compile encodes binary data
  my $answer    = $call-&gt;(image =&gt; $binary_image);
  # to enable use of MTOM
  use XML::Compile::XOP;
  my $xop       = XML::Compile::XOP-&gt;new;
  my $xop_image = $xop-&gt;bytes($binary_image);
  my $answer    = $call-&gt;(image =&gt; $xop_image);
  # returned XOPs in SOAP
  my ($answer, $trace, $xop) = $wsdl-&gt;call($operation)-&gt;(%data);
  print $_-&gt;string for @$xop;   # See XML::Compile::XOP::Include</code></pre><h2>DESCRIPTION</h2>
<p>The SOAP Message Transmission Optimization Mechanism (MTOM) is designed for SOAP1.2, but also usable for SOAP1.1. It optimizes the transport of binary information (like images) which are part of the XML message: in stead of base64 encoding them adding 25% to the size of the data, these binaries are added as pure binary attachment to the SOAP message.</p>
<p>In the official specification, the XML message will be created first with the base64 representation of the data in it. Only at transmission, a preprocessor XOP (XML-binary Optimized Packaging) extracts those components to be send separately. In Perl, we have to be more careful about performance. Therefore, the path via encoding to base64 and then decoding it back to binary in the sender (and the reverse process for the receiver) is avoided.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$obj-&gt;<b>bytes</b>( &lt;STRING|SCALAR&gt;, %options )</dt> 
<dd>Create a XML::Compile::XOP::Include object which sources from a STRING (representing bytes) or a SCALAR reference to such a string. With the %options, you can overrule defaults generated for the &quot;Include&quot; object. <p>example: use of <b>bytes()</b></p>  <pre>  my $data = $xop-&gt;bytes($string, type =&gt; 'text/html');
  # $data is a XML::Compile::XOP::Include
    </pre> </dd> 
<dt>$obj-&gt;<b>file</b>( &lt;$filename|$fh&gt;, %options )</dt> 
<dd>Create a XML::Compile::XOP::Include object which sources from a FILE specified by NAME or HANDLE. With the %options, you can overrule defaults generated for the &quot;Include&quot; object. <p>example: use of <b>file()</b></p>  <pre>  use MIME::Types;
  my $mimetypes = MIME::Types-&gt;new;
  my $type = $mimetypes-&gt;mimeTypeOf($fn);
  my $data = $xop-&gt;file($fn, type =&gt; $fn);
  # $data is a XML::Compile::XOP::Include
    </pre> </dd> 
<dt>XML::Compile::XOP-&gt;<b>new</b>(%options)</dt> 
<dd> <pre> -Option         --Default
  hostname         'localhost'
  xmlmime_version  XMIME11
  xop_version      XOP10
    </pre> </dd>
</dl> <dl> 
<dt>hostname =&gt; STRING</dt> 
<dd>This is used as part of generated Content-IDs, which have the form of a email address.</dd> 
<dt>xmlmime_version =&gt; URI</dt> 
 
<dt>xop_version =&gt; URI</dt> 

</dl>   <h2>SEE ALSO</h2>
<dl> 
<dt>MTOM SOAP1.2: <i>http://www.w3.org/TR/soap12-mtom/</i></dt> 
 
<dt>MTOM SOAP1.1: <i>http://schemas.xmlsoap.org/soap/mtom/SOAP11MTOM10.pdf</i></dt> 
 
<dt>XOP: <i>http://www.w3.org/TR/xop10/</i></dt> 
 
<dt>XMLMIME: <i>http://www.w3.org/TR/xml-media-types</i></dt> 

</dl> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile-SOAP distribution version 3.28, built on August 01, 2022. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2007-2022 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
