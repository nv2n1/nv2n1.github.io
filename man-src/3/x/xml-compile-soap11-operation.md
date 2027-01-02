---
title: "XML::Compile::SOAP11::Operation(3)"
name: "xml-compile-soap11-operation"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-soap11-operation/"
description: "XML::Compile::SOAP11::Operation – defines a SOAP11 interaction"
---

<p>XML::Compile::SOAP11::Operation – defines a SOAP11 interaction</p> <h2>INHERITANCE</h2>
<pre> XML::Compile::SOAP11::Operation
   is a XML::Compile::SOAP::Operation
</pre> <h2>SYNOPSIS</h2>
<pre><code> # object created by XML::Compile::WSDL*
 my $op = $wsdl-&gt;operation('GetStockPrices');
 $op-&gt;explain($wsdl, PERL =&gt; 'INPUT', recurse =&gt; 1);</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this type define one possible SOAP11 interaction, either client side or server side.</p>
<p>Extends &quot;DESCRIPTION&quot; in XML::Compile::SOAP::Operation.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in XML::Compile::SOAP::Operation.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in XML::Compile::SOAP::Operation.</p>
<dl> 
<dt>XML::Compile::SOAP11::Operation-&gt;<b>new</b>(%options)</dt> 
<dd>&quot;input_def&quot;, &quot;output_def&quot; and &quot;fault_def&quot; are HASHes which contain the input and output message header, body and fault-header definitions in WSDL1.1 style.  <pre> -Option     --Defined in                   --Default
  action       XML::Compile::SOAP::Operation  undef
  endpoints    XML::Compile::SOAP::Operation  []
  fault_def                                   &lt;undef&gt;
  input_def                                   &lt;undef&gt;
  kind         XML::Compile::SOAP::Operation  &lt;required&gt;
  name         XML::Compile::SOAP::Operation  &lt;required&gt;
  output_def                                  &lt;undef&gt;
  schemas      XML::Compile::SOAP::Operation  &lt;required&gt;
  server_type  XML::Compile::SOAP::Operation  undef
  style                                       'document'
  transport    XML::Compile::SOAP::Operation  'HTTP'
    </pre> </dd>
</dl> <dl> 
<dt>action =&gt; STRING</dt> 
 
<dt>endpoints =&gt; ADDRESS|ARRAY</dt> 
 
<dt>fault_def =&gt; HASH</dt> 
 
<dt>input_def =&gt; HASH</dt> 
 
<dt>kind =&gt; 'one-way'|...</dt> 
 
<dt>name =&gt; STRING</dt> 
 
<dt>output_def =&gt; HASH</dt> 
 
<dt>schemas =&gt; XML::Compile::Cache</dt> 
 
<dt>server_type =&gt; NAME</dt> 
 
<dt>style =&gt; 'document'|'rpc'</dt> 
 
<dt>transport =&gt; URI|'HTTP'</dt> 

</dl>  <h3>Accessors</h3>
<p>Extends &quot;Accessors&quot; in XML::Compile::SOAP::Operation.</p>
<dl> 
<dt>$obj-&gt;<b>bindingName</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::SOAP::Operation</dd> 
<dt>$obj-&gt;<b>clientClass</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::SOAP::Operation</dd> 
<dt>$obj-&gt;<b>endPoints</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::SOAP::Operation</dd> 
<dt>$obj-&gt;<b>kind</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::SOAP::Operation</dd> 
<dt>$obj-&gt;<b>longName</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::SOAP::Operation</dd> 
<dt>$obj-&gt;<b>name</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::SOAP::Operation</dd> 
<dt>$obj-&gt;<b>portName</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::SOAP::Operation</dd> 
<dt>$obj-&gt;<b>schemas</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::SOAP::Operation</dd> 
<dt>$obj-&gt;<b>serverClass</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::SOAP::Operation</dd> 
<dt>$obj-&gt;<b>serviceName</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::SOAP::Operation</dd> 
<dt>$obj-&gt;<b>soapAction</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::SOAP::Operation</dd> 
<dt>$obj-&gt;<b>style</b>()</dt> 
 
<dt>$obj-&gt;<b>version</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::SOAP::Operation</dd> 
<dt>$obj-&gt;<b>wsaAction</b>('INPUT'|'OUTPUT')</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::SOAP::Operation</dd>
</dl> <h3>Modify</h3>
<p>Operations are often modified by SOAP extensions. See XML::Compile::SOAP::WSA, for instance. Also demonstrated in the FAQ, XML::Compile::SOAP::FAQ.</p>
<dl> 
<dt>$obj-&gt;<b>addHeader</b>( &lt;'INPUT'|'OUTPUT'|'FAULT'&gt;, $label, $element, %options )</dt> 
<dd>Add a header definitions. Many protocols on top of SOAP, like WSS, add headers to the operations which are not specified in the WSDL. <p>[2.31] When you add a header with same $label again, it will get silently ignored unless the $element type differs. An $element is either a full type or a [3.00] prefixed type.</p>  <pre> -Option        --Default
  destination     undef
  mustUnderstand  undef
    </pre> </dd>
</dl> <dl> 
<dt>destination =&gt; ROLE</dt> 
<dd>[2.33] adds the destination attribute.</dd> 
<dt>mustUnderstand =&gt; BOOLEAN</dt> 
<dd>[2.33] adds the mustUnderstand attribute.</dd>
</dl>  <h3>Handlers</h3>
<p>Extends &quot;Handlers&quot; in XML::Compile::SOAP::Operation.</p>
<dl> 
<dt>$obj-&gt;<b>compileClient</b>(%options)</dt> 
<dd>Returns one CODE reference which handles the processing for this operation. Options &quot;transporter&quot;, &quot;transport_hook&quot;, and &quot;endpoint&quot; are passed to <b>compileTransporter()</b>. <p>You pass that CODE reference an input message of the correct type, as pure Perl HASH structure. An 'request-response' operation will return then answer, or &quot;undef&quot; in case of failure. An 'one-way' operation with return &quot;undef&quot; in case of failure, and a true value when successful.</p> <p>You <b>cannot</b> pass options for <b>XML::Compile::Schema::compile()</b>, like &quot;&lt;sloppy_integers =&quot; 0&gt;&gt;, hooks or typemaps this way. Provide these to the &quot;::WSDL&quot; or other &quot;::Cache&quot; object which defines the types, via &quot;new&quot; option &quot;opts_rw&quot; and friends.</p> </dd> 
<dt>$obj-&gt;<b>compileHandler</b>(%options)</dt> 
<dd>Prepare the routines which will decode the request and encode the answer, as will be run on the server. The XML::Compile::SOAP::Server will connect these. All %options will get passed to <b>XML::Compile::SOAP11::Server::compileHandler()</b>  <pre> -Option  --Default
  callback  &lt;required&gt;
  selector  &lt;from input def&gt;
    </pre> </dd>
</dl> <dl> 
<dt>callback =&gt; CODE</dt> 
 
<dt>selector =&gt; CODE</dt> 
<dd>Determines whether the handler belongs to a received message.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>compileTransporter</b>(%options)</dt> 
<dd>Inherited, see &quot;Handlers&quot; in XML::Compile::SOAP::Operation</dd>
</dl> <h3>Helpers</h3>
<p>Extends &quot;Helpers&quot; in XML::Compile::SOAP::Operation.</p>
<dl> 
<dt>$obj-&gt;<b>explain</b>($wsdl, $format, $direction, %options)</dt> 
<dd>[since 2.13] <p>Dump an annotated structure showing how the operation works, helping developers to understand the schema. The $format must be string &quot;PERL&quot;. ($format &quot;XML&quot; is not yet supported)</p> <p>When the $direction is string &quot;INPUT&quot;, it will return the message which the client sends to the server (input for the server). The &quot;OUTPUT&quot; message is sent as response by the server.</p> <p>All %options besides those described here are passed to <b>XML::Compile::Schema::template()</b>, when &quot;recurse&quot; is enabled.</p>  <pre> -Option     --Default
  recurse      &lt;false&gt;
  skip_header  &lt;false&gt;
    </pre> </dd>
</dl> <dl> 
<dt>recurse =&gt; BOOLEAN</dt> 
<dd>Append the templates of all the part structures.</dd> 
<dt>skip_header =&gt; BOOLEAN</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>parsedWSDL</b>(%options)</dt> 
<dd>Inherited, see &quot;Helpers&quot; in XML::Compile::SOAP::Operation</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile-SOAP distribution version 3.28, built on August 01, 2022. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2007-2022 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
