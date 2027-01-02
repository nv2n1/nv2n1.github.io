---
title: "XML::Compile::SOAP::Operation(3)"
name: "xml-compile-soap-operation"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-soap-operation/"
description: "XML::Compile::SOAP::Operation – base-class for possible interactions"
---

<p>XML::Compile::SOAP::Operation – base-class for possible interactions</p> <h2>INHERITANCE</h2>
<pre> XML::Compile::SOAP::Operation is extended by
   XML::Compile::SOAP11::Operation
   XML::Compile::SOAP12::Operation
</pre> <h2>SYNOPSIS</h2>
<pre><code> # created by XML::Compile::WSDL11
 my $op = $wsdl-&gt;operation('GetStockPrices');</code></pre><h2>DESCRIPTION</h2>
<p>These objects are created by XML::Compile::WSDL11, grouping information about a certain specific message interchange between a client and a server.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>XML::Compile::SOAP::Operation-&gt;<b>new</b>(%options)</dt> 
<dd> <pre> -Option     --Default
  action       undef
  endpoints    []
  kind         &lt;required&gt;
  name         &lt;required&gt;
  schemas      &lt;required&gt;
  server_type  undef
  transport    'HTTP'
    </pre> </dd>
</dl> <dl> 
<dt>action =&gt; STRING</dt> 
<dd>Some string which is referring to the action which is taken. For SOAP protocols, this defines the soapAction header.</dd> 
<dt>endpoints =&gt; ADDRESS|ARRAY</dt> 
<dd>Where to contact the server.</dd> 
<dt>kind =&gt; 'one-way'|...</dt> 
<dd>This returns the type of operation this is. There are four kinds, which are returned as strings &quot;one-way&quot;, &quot;request-response&quot;, &quot;sollicit-response&quot;, and &quot;notification&quot;. The latter two are initiated by a server, the former two by a client.</dd> 
<dt>name =&gt; STRING</dt> 
 
<dt>schemas =&gt; XML::Compile::Cache</dt> 
 
<dt>server_type =&gt; NAME</dt> 
<dd>Most server implementations show some problems. Also, servers may produce responses using their own namespaces (like for error codes). When you know which server you are talking to, the quirks of the specific server type can be loaded. Read more in the &quot;Supported servers&quot; in XML::Compile::SOAP.</dd> 
<dt>transport =&gt; URI|'HTTP'</dt> 
<dd>&quot;HTTP&quot; is short for &quot;http://schemas.xmlsoap.org/soap/http/&quot;, which is a constant to indicate that transport should use the HyperText Transfer Protocol.</dd>
</dl>  <h3>Accessors</h3>
<dl> 
<dt>$obj-&gt;<b>bindingName</b>()</dt> 
 
<dt>$obj-&gt;<b>clientClass</b>()</dt> 
<dd>Returns the class name which implements the Client side for this protocol.</dd> 
<dt>$obj-&gt;<b>endPoints</b>()</dt> 
<dd>Returns the list of alternative URLs for the end-point, which should be defined within the service's port declaration.</dd> 
<dt>$obj-&gt;<b>kind</b>()</dt> 
 
<dt>$obj-&gt;<b>longName</b>()</dt> 
<dd>[3.06] prefix the service name before the operation name, to make it really unique. A &quot;#&quot; is used as separator.</dd> 
<dt>$obj-&gt;<b>name</b>()</dt> 
 
<dt>$obj-&gt;<b>portName</b>()</dt> 
 
<dt>$obj-&gt;<b>schemas</b>()</dt> 
 
<dt>$obj-&gt;<b>serverClass</b>()</dt> 
<dd>Returns the class name which implements the Server side for this protocol.</dd> 
<dt>$obj-&gt;<b>serviceName</b>()</dt> 
 
<dt>$obj-&gt;<b>soapAction</b>()</dt> 
<dd>Used for the &quot;soapAction&quot; header in HTTP transport, for routing messages through firewalls.</dd> 
<dt>$obj-&gt;<b>version</b>()</dt> 
 
<dt>$obj-&gt;<b>wsaAction</b>('INPUT'|'OUTPUT')</dt> 
<dd>Only available when &quot;XML::Compile::SOAP::WSA&quot; is loaded. It specifies the name of the operation in the WSA header. With &quot;INPUT&quot;, it is the Action to be used with a message sent to the server (input to the server). The &quot;OUTPUT&quot; is used by the server in its message back.</dd>
</dl> <h3>Handlers</h3>
<dl> 
<dt>$obj-&gt;<b>compileClient</b>(%options)</dt> 
<dd>Returns one CODE reference which handles the conversion from a perl data-structure into a request message, the transmission of the request, the receipt of the answer, and the decoding of that answer into a Perl data-structure.</dd> 
<dt>$obj-&gt;<b>compileHandler</b>(%options)</dt> 
<dd>Returns a code reference which translates in incoming XML message into Perl a data-structure, then calls the callback. The result of the callback is encoded from Perl into XML and returned.  <pre> -Option  --Default
  callback  &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>callback =&gt; CODE</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>compileTransporter</b>(%options)</dt> 
<dd>Create the transporter code for a certain specific target.  <pre> -Option        --Default
  endpoint        &lt;from WSDL&gt;
  server          undef
  transport_hook  undef
  transporter     &lt;created&gt;
    </pre> </dd>
</dl> <dl> 
<dt>endpoint =&gt; URI|ARRAY-of-URI</dt> 
<dd>Overrule the destination address(es).</dd> 
<dt>server =&gt; URI-HOST</dt> 
<dd>Overrule only the server part in the endpoint, not the whole endpoint. This could be a string like &quot;username:password@myhost:4711&quot;. Only used when no explicit &quot;endpoint&quot; is provided.</dd> 
<dt>transport_hook =&gt; CODE</dt> 
<dd>Passed to XML::Compile::Transport::compileClient(hook). Can be used to create off-line tests and last resort work-arounds. See the DETAILs chapter in the XML::Compile::Transport manual page.</dd> 
<dt>transporter =&gt; CODE|XML::Compile::Transport-object</dt> 
<dd>The routine which will be used to exchange the data with the server. This code is created by an <b>XML::Compile::Transport::compileClient()</b> extension. <p>By default, a transporter compatible to the protocol is created. However, in most cases you want to reuse one (HTTP1.1) connection to a server.</p> <p>[3.14] You may provide a XML::Compile::Transport object as well. Its <b>compileClient()</b> will be called for you.</p> </dd>
</dl>  <h3>Helpers</h3>
<dl> 
<dt>$obj-&gt;<b>explain</b>($wsdl, $format, $direction, %options)</dt> 
<dd>Dump an annotated structure showing how the operation works, helping developers to understand the schema. $format is &quot;PERL&quot; or &quot;XML&quot;. <p>The $direction is &quot;INPUT&quot;, it will return the message which the client sends to the server (input for the server). The &quot;OUTPUT&quot; message is sent as response by the server.</p> </dd> 
<dt>$obj-&gt;<b>parsedWSDL</b>(%options)</dt> 
<dd>[2.29] For some purposes, it is useful to get access to the parsed WSDL structure. <p><b>Be aware</b> that the structure returned is consided &quot;internal&quot; and strongly influenced by behavior of XML::Compile; backwards compatibility will not be maintained at all cost.</p> <p>You can use <b>XML::Compile::Schema::template()</b> format &quot;TREE&quot; to get more details about the element types mentioned in this structure.</p> <p>example:</p>  <pre>  use Data::Dumper;
  $Data::Dumper::Indent    = 1;
  $Data::Dumper::Quotekeys = 0;
  print Dumper $op-&gt;parsedWSDL;
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile-SOAP distribution version 3.28, built on August 01, 2022. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2007-2022 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
