---
title: "XML::Compile::Transport::SOAPHTTP(3)"
name: "xml-compile-transport-soaphttp"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-transport-soaphttp/"
description: "XML::Compile::Transport::SOAPHTTP – exchange XML-SOAP via HTTP"
---

<p>XML::Compile::Transport::SOAPHTTP – exchange XML-SOAP via HTTP</p> <h2>INHERITANCE</h2>
<pre> XML::Compile::Transport::SOAPHTTP
   is a XML::Compile::Transport
   is a XML::Compile::SOAP::Extension
</pre> <h2>SYNOPSIS</h2>
<pre><code> use XML::Compile::Transport::SOAPHTTP;
 my $http = XML::Compile::Transport::SOAPHTTP-&gt;new(@options);
 my $send = $http-&gt;compileClient(@options2);
 my $call = $wsdl-&gt;compileClient
   ( operation =&gt; 'some-port-name'
   , transport =&gt; $send
   );
 my ($xmlout, $trace) = $call-&gt;($xmlin);
 $wsdl-&gt;compileCalls(transport =&gt; $send);</code></pre><h2>DESCRIPTION</h2>
<p>This module handles the exchange of (XML) messages, according to the rules of SOAP (any version). The module does not known how to parse or compose XML, but only worries about the HTTP aspects.</p>
<p>Extends &quot;DESCRIPTION&quot; in XML::Compile::Transport.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in XML::Compile::Transport.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in XML::Compile::Transport.</p>
<dl> 
<dt>XML::Compile::Transport::SOAPHTTP-&gt;<b>new</b>(%options)</dt> 
<dd>Create a SOAP-over-HTTP handler, implemented as a wrapper around LWP::UserAgent. <p>If you need to change UserAgent settings (for instance at runtime), you can always directly access the internal &quot;LWP::UserAgent&quot; object via <b>userAgent()</b>.</p> <p><b>Warning:</b> The &quot;ssl_opts&quot;, &quot;keep_alive&quot; and &quot;timeout&quot; options are only used when an default internal &quot;LWP::UserAgent&quot; is created; this is only once in a program. Later instantiations of this ::SOAPHTTP will share that default agent, even though these passed parameters have different parameters. If that is not what you want, then pass your own &quot;user_agent&quot; object to the constructor to avoid the use of the default.</p>  <pre> -Option    --Defined in             --Default
  address     XML::Compile::Transport  'http://localhost'
  charset     XML::Compile::Transport  'UTF-8'
  keep_alive                           &lt;true&gt;
  ssl_opts                             &lt;undef&gt;
  timeout                              180
  user_agent                           &lt;created when needed&gt;
    </pre> </dd>
</dl> <dl> 
<dt>address =&gt; URI|ARRAY-of-URI</dt> 
 
<dt>charset =&gt; STRING</dt> 
 
<dt>keep_alive =&gt; BOOLEAN</dt> 
<dd>When connection can be re-used.</dd> 
<dt>ssl_opts =&gt; HASH</dt> 
<dd>[3.28] In case you need to use https, but are not interested in checking (or even configuring) certificates, you may want to pass &quot;verify_hostname =&gt; 0&quot;.</dd> 
<dt>timeout =&gt; SECONDS</dt> 
<dd>The maximum time for a single connection before the client will close it. The server may close it earlier. Do not set the timeout too long, because you want objects to be cleaned-up.</dd> 
<dt>user_agent =&gt; LWP::UserAgent object</dt> 
<dd>If you do not pass your own user agent, a default will be created for you.</dd>
</dl>  <h3>WSDL11</h3>
<p>Extends &quot;WSDL11&quot; in XML::Compile::Transport.</p>
<dl> 
<dt>$obj-&gt;<b>wsdl11Init</b>($wsdl, $args)</dt> 
 
<dt>XML::Compile::Transport::SOAPHTTP-&gt;<b>wsdl11Init</b>($wsdl, $args)</dt> 
<dd>Inherited, see &quot;WSDL11&quot; in XML::Compile::SOAP::Extension</dd>
</dl> <h3>SOAP11</h3>
<p>Extends &quot;SOAP11&quot; in XML::Compile::Transport.</p>
<dl> 
<dt>$obj-&gt;<b>soap11ClientWrapper</b>($operation, $call, $args)</dt> 
<dd>Inherited, see &quot;SOAP11&quot; in XML::Compile::SOAP::Extension</dd> 
<dt>$obj-&gt;<b>soap11HandlerWrapper</b>($operation, $callback, $args)</dt> 
<dd>Inherited, see &quot;SOAP11&quot; in XML::Compile::SOAP::Extension</dd> 
<dt>$obj-&gt;<b>soap11OperationInit</b>($operation, $args)</dt> 
 
<dt>XML::Compile::Transport::SOAPHTTP-&gt;<b>soap11OperationInit</b>($operation, $args)</dt> 
<dd>Inherited, see &quot;SOAP11&quot; in XML::Compile::SOAP::Extension</dd>
</dl> <h3>SOAP12</h3>
<p>Extends &quot;SOAP12&quot; in XML::Compile::Transport.</p>
<dl> 
<dt>$obj-&gt;<b>soap12ClientWrapper</b>($operation, $call, $args)</dt> 
<dd>Inherited, see &quot;SOAP12&quot; in XML::Compile::SOAP::Extension</dd> 
<dt>$obj-&gt;<b>soap12HandlerWrapper</b>($operation, $callback, $args)</dt> 
<dd>Inherited, see &quot;SOAP12&quot; in XML::Compile::SOAP::Extension</dd> 
<dt>$obj-&gt;<b>soap12OperationInit</b>($operation, $args)</dt> 
 
<dt>XML::Compile::Transport::SOAPHTTP-&gt;<b>soap12OperationInit</b>($operation, $args)</dt> 
<dd>Inherited, see &quot;SOAP12&quot; in XML::Compile::SOAP::Extension</dd>
</dl> <h3>Accessors</h3>
<p>Extends &quot;Accessors&quot; in XML::Compile::Transport.</p>
<dl> 
<dt>$obj-&gt;<b>address</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::Transport</dd> 
<dt>$obj-&gt;<b>addresses</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::Transport</dd> 
<dt>$obj-&gt;<b>charset</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in XML::Compile::Transport</dd> 
<dt>$obj-&gt;<b>defaultUserAgent</b>()</dt> 
 
<dt>XML::Compile::Transport::SOAPHTTP-&gt;<b>defaultUserAgent</b>()</dt> 
<dd>[3.07] Returns the used LWP::UserAgent, available after the compilation of the SOAP call(s).</dd> 
<dt>$obj-&gt;<b>userAgent</b>( [$agent|&lt;undef, %options&gt;] )</dt> 
<dd>Returns the User Agent which will be used. You may change the configuration of the $agent (the returned LWP::UserAgent object) or provide one yourself. See also new(user_agent). <p>Changes to the agent configuration can be made before or after the compilation, or even inbetween SOAP calls.</p> </dd>
</dl> <h3>Handlers</h3>
<p>Extends &quot;Handlers&quot; in XML::Compile::Transport.</p>
<dl> 
<dt>$obj-&gt;<b>compileClient</b>(%options)</dt> 
<dd>Compile an HTTP client handler. Returned is a subroutine which is called with a text represenation of the XML request, or an XML::LibXML tree. In SCALAR context, an XML::LibXML parsed tree of the answer message is returned. In LIST context, that answer is followed by a HASH which contains trace information.  <pre> -Option    --Defined in             --Default
  action                               ''
  header                               &lt;created&gt;
  hook        XML::Compile::Transport  &lt;undef&gt;
  kind                                 'request-response'
  method                               'POST'
  mime_type                            &lt;depends on soap version&gt;
  mpost_id                             42
  soap                                 'SOAP11'
  xml_format  XML::Compile::Transport  0
    </pre> </dd>
</dl> <dl> 
<dt>action =&gt; URI</dt> 
 
<dt>header =&gt; HTTP::Headers object</dt> 
<dd>Versions of XML::Compile, XML::Compile::SOAP, and LWP will be added to simplify bug reports.</dd> 
<dt>hook =&gt; CODE</dt> 
 
<dt>kind =&gt; DIRECTION</dt> 
<dd>What kind of interactie, based on the four types defined by <b><a href="/docs/linux/man/1-wsdl/">WSDL</a></b>(1): &quot;notification-operation&quot; (server initiated, no answer required), &quot;one-way&quot; (client initiated, no answer required), &quot;request-response&quot; (client initiated, the usual in both directions), &quot;solicit-response&quot; (server initiated &quot;challenge&quot;).</dd> 
<dt>method =&gt; 'POST'|'M-POST'</dt> 
<dd>With &quot;POST&quot;, you get the standard HTTP exchange. The &quot;M-POST&quot; is implements the (Microsoft) HTTP Extension Framework. Some servers accept both, other require a specific request.</dd> 
<dt>mime_type =&gt; STRING</dt> 
 
<dt>mpost_id =&gt; INTEGER</dt> 
<dd>With method &quot;M-POST&quot;, the header extension fields require (any) number to be grouped.</dd> 
<dt>soap =&gt; 'SOAP11'|'SOAP12'|OBJECT</dt> 
 
<dt>xml_format =&gt; 0|1|2</dt> 

</dl> <p>example: create a client</p>

<pre> my $trans = XML::Compile::Transport::SOAPHTTP-&gt;new
   ( address =&gt; 'http://www.stockquoteserver.com/StockQuote'
   );
 my $call = $trans-&gt;compileClient
   ( action  =&gt; 'http://example.com/GetLastTradePrice'
   );
 # $request and $answer are XML::LibXML trees!
 # see XML::Compile::SOAP::Client::compileClient() for wrapper which
 # converts from and to Perl data structures.
 my ($answer, $trace) = $call-&gt;($request);
 my $answer = $call-&gt;($request); # drop $trace info immediately
</pre> <dl> 
<dt>$obj-&gt;<b>headerAddVersions</b>($header)</dt> 
 
<dt>XML::Compile::Transport::SOAPHTTP-&gt;<b>headerAddVersions</b>($header)</dt> 
<dd>Adds some lines about module versions, which may help debugging or error reports. This is called when a new client or server is being created.</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in XML::Compile::Transport.</p> <h2>Helpers</h2>
<p>Extends &quot;Helpers&quot; in XML::Compile::Transport.</p>
<dl> 
<dt>XML::Compile::Transport::SOAPHTTP-&gt;<b>register</b>($uri)</dt> 
<dd>Inherited, see &quot;Helpers&quot; in XML::Compile::Transport</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile-SOAP distribution version 3.28, built on August 01, 2022. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2007-2022 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
