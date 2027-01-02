---
title: "XML::Compile::SOAP::Server(3)"
name: "xml-compile-soap-server"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-soap-server/"
description: "XML::Compile::SOAP::Server – server-side SOAP message processing"
---

<p>XML::Compile::SOAP::Server – server-side SOAP message processing</p> <h2>INHERITANCE</h2>
<pre> XML::Compile::SOAP::Server is extended by
   XML::Compile::SOAP11::Server
   XML::Compile::SOAP12::Server
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # used by distribution XML::Compile::SOAP::Daemon
  my $soap   = XML::Compile::SOAP11::Server-&gt;new;
  my $input  = $soap-&gt;compileMessage('RECEIVER', ...);
  my $output = $soap-&gt;compileMessage('SENDER', ...);
  $soap-&gt;compileHandler
    ( name =&gt; $name, input =&gt; $input, output =&gt; $output
    , callback =&gt; \$my_handler
    );
  my $daemon = XML::Compile::SOAP::HTTPDaemon-&gt;new(...);
  $daemon-&gt;addHandler($type =&gt; $daemon);</code></pre><h2>DESCRIPTION</h2>
<p>This class defines methods that each server for the SOAP message exchange protocols must implement.</p> <h2>METHODS</h2> <h3>Instantiation</h3>
<p>This object can not be instantiated, but is only used as secundary base class. The primary must contain the &quot;new&quot;.</p>
<dl> 
<dt>XML::Compile::SOAP::Server-&gt;<b>new</b>(%options)</dt> 
<dd> <pre> -Option--Default
  role    'NEXT'
    </pre> </dd>
</dl> <dl> 
<dt>role =&gt; URI</dt> 
<dd>In SOAP1.1, the term is 'actor', but SOAP1.2 has renamed this into 'role': the role [this daemon] plays in the transport protocol. <p>Please use the role abbreviations as provided by the protocol implementations when possible: they will be translated into the right URI on time. See <b>XML::Compile::SOAP::roleAbbreviation()</b> and the constants defined in XML::Compile::SOAP::Util</p> </dd>
</dl>  <h3>Accessors</h3>
<dl> 
<dt>$obj-&gt;<b>role</b>()</dt> 
<dd>Returns the URI of the role (actor) of this server.</dd>
</dl> <h3>Actions</h3>
<dl> 
<dt>$obj-&gt;<b>compileFilter</b>(%options)</dt> 
<dd>This routine returns a CODE reference which can be used for compileHandler(selector); so see whether a certain message has arrived. On the moment, only the first &quot;body&quot; element is used to determine that.  <pre> -Option--Default
  body    []
  fault   &lt;undef&gt;
  header  &lt;undef&gt;
  style   'document'
    </pre> </dd>
</dl> <dl> 
<dt>body =&gt; ARRAY-of-TYPES</dt> 
 
<dt>fault =&gt; ARRAY-of-TYPES</dt> 
 
<dt>header =&gt; ARRAY-of-TYPES</dt> 
 
<dt>style =&gt; 'rpc'|'document'</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>compileHandler</b>(%options)</dt> 
<dd>Returns an HTTP status code and an XML::LibXML::Document pair.  <pre> -Option  --Default
  callback  &lt;fault: not implemented&gt;
  decode    &lt;undef&gt;
  encode    &lt;undef&gt;
  name      &lt;required&gt;
  selector  sub {0}
    </pre> </dd>
</dl> <dl> 
<dt>callback =&gt; CODE</dt> 
<dd>As input, the SERVER object and the translated input message (Perl version) are passed in. As output, a suitable output structure must be produced. If the callback is not set, then a fault message will be returned to the user.</dd> 
<dt>decode =&gt; CODE</dt> 
<dd>The CODE reference is used to decode the (parsed) XML input message into the pure Perl request. The reference is a READER, created with <b>XML::Compile::Schema::compile()</b>. If no input decoder is specified, then the callback handler will be called with the un-decoded XML::LibXML::Document node.</dd> 
<dt>encode =&gt; CODE</dt> 
<dd>The CODE reference is used to encode the Perl answer structure into the output message. The reference is a WRITER. created with <b>XML::Compile::Schema::compile()</b>. If no output encoder is specified, then the callback must return an XML::LibXML::Document, or only produce error messages.</dd> 
<dt>name =&gt; STRING</dt> 
<dd>The identification for this action, for instance used for logging. When the action is created via a WSDL, the portname will be used here. <p>It is a pity that the portname is not passed in the SOAP message, because it is not so easy to detect which handler must be called.</p> </dd> 
<dt>selector =&gt; CODE</dt> 
<dd>One way or the other, you have to figure-out whether a message addresses a certain process. The callback will only be used if the CODE reference specified here returns a true value. <p>The CODE reference will be called with the XML version of the message, and a HASH which contains the information about the XML collected with <b>XML::Compile::SOAP::messageStructure()</b> plus the &quot;soap_version&quot; entry.</p> </dd>
</dl> 
<dl> 
<dt>XML::Compile::SOAP::Server-&gt;<b>faultWriter</b>()</dt> 
<dd>Returns a CODE reference which can be used to produce faults.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile-SOAP distribution version 3.28, built on August 01, 2022. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2007-2022 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
