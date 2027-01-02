---
title: "XML::Compile::Transport(3)"
name: "xml-compile-transport"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-transport/"
description: "XML::Compile::Transport – base class for XML transporters"
---

<p>XML::Compile::Transport – base class for XML transporters</p> <h2>INHERITANCE</h2>
<pre> XML::Compile::Transport
   is a XML::Compile::SOAP::Extension
 XML::Compile::Transport is extended by
   XML::Compile::Transport::SOAPHTTP
   XML::Compile::Transport::SOAPHTTP_AnyEvent
</pre> <h2>SYNOPSIS</h2>
<pre><code> use XML::Compile::Transport::SOAPHTTP;
 my $trans  = XML::Compile::Transport::SOAPHTTP-&gt;new(...);
 my $call   = $trans-&gt;compileClient(...);
 my ($xmlout, $trace) = $call-&gt;($xmlin);
 my $xmlout = $call-&gt;($xmlin);   # when no trace needed</code></pre><h2>DESCRIPTION</h2>
<p>This module defines the exchange of (XML) messages. The module does not known how to parse or compose XML, but only worries about the transport aspects.</p>
<p>On the moment, there are three transporter implementations:</p>
<dl> 
<dt>XML::Compile::Transport::SOAPHTTP</dt> 
<dd>implements an synchronous message exchange; the library waits for an answer before it returns to the user application. The information is exchanged using HTTP with SOAP encapsulation (SOAP also defines a transport protocol over HTTP without encapsulation)</dd> 
<dt>XML::Compile::Transport::SOAPHTTP_AnyEvent</dt> 
<dd>Event-driven implementation, based on AnyEvent. The user provides a callback to handle responses. Many queries can be spawned in parallel, in a single process. Find this in a separate distribution.</dd> 
<dt>XML::Compile::Transport::SOAPHTTP_MojoUA</dt> 
<dd>Event-driven implementation, which fits in the Mojolicious infrastructure. Find this in a separate distribution.</dd>
</dl>
<p>Extends &quot;DESCRIPTION&quot; in XML::Compile::SOAP::Extension.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in XML::Compile::SOAP::Extension.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in XML::Compile::SOAP::Extension.</p>
<dl> 
<dt>XML::Compile::Transport-&gt;<b>new</b>(%options)</dt> 
<dd> <pre> -Option --Default
  address  'http://localhost'
  charset  'UTF-8'
    </pre> </dd>
</dl> <dl> 
<dt>address =&gt; URI|ARRAY-of-URI</dt> 
<dd>One or more URI which represents the servers.</dd> 
<dt>charset =&gt; STRING</dt> 

</dl>  <h3>WSDL11</h3>
<p>Extends &quot;WSDL11&quot; in XML::Compile::SOAP::Extension.</p>
<dl> 
<dt>$obj-&gt;<b>wsdl11Init</b>($wsdl, $args)</dt> 
 
<dt>XML::Compile::Transport-&gt;<b>wsdl11Init</b>($wsdl, $args)</dt> 
<dd>Inherited, see &quot;WSDL11&quot; in XML::Compile::SOAP::Extension</dd>
</dl> <h3>SOAP11</h3>
<p>Extends &quot;SOAP11&quot; in XML::Compile::SOAP::Extension.</p>
<dl> 
<dt>$obj-&gt;<b>soap11ClientWrapper</b>($operation, $call, $args)</dt> 
<dd>Inherited, see &quot;SOAP11&quot; in XML::Compile::SOAP::Extension</dd> 
<dt>$obj-&gt;<b>soap11HandlerWrapper</b>($operation, $callback, $args)</dt> 
<dd>Inherited, see &quot;SOAP11&quot; in XML::Compile::SOAP::Extension</dd> 
<dt>$obj-&gt;<b>soap11OperationInit</b>($operation, $args)</dt> 
 
<dt>XML::Compile::Transport-&gt;<b>soap11OperationInit</b>($operation, $args)</dt> 
<dd>Inherited, see &quot;SOAP11&quot; in XML::Compile::SOAP::Extension</dd>
</dl> <h3>SOAP12</h3>
<p>Extends &quot;SOAP12&quot; in XML::Compile::SOAP::Extension.</p>
<dl> 
<dt>$obj-&gt;<b>soap12ClientWrapper</b>($operation, $call, $args)</dt> 
<dd>Inherited, see &quot;SOAP12&quot; in XML::Compile::SOAP::Extension</dd> 
<dt>$obj-&gt;<b>soap12HandlerWrapper</b>($operation, $callback, $args)</dt> 
<dd>Inherited, see &quot;SOAP12&quot; in XML::Compile::SOAP::Extension</dd> 
<dt>$obj-&gt;<b>soap12OperationInit</b>($operation, $args)</dt> 
 
<dt>XML::Compile::Transport-&gt;<b>soap12OperationInit</b>($operation, $args)</dt> 
<dd>Inherited, see &quot;SOAP12&quot; in XML::Compile::SOAP::Extension</dd>
</dl> <h3>Accessors</h3>
<dl> 
<dt>$obj-&gt;<b>address</b>()</dt> 
<dd>Get a server address to contact. If multiple addresses were specified, than one is chosen at random.</dd> 
<dt>$obj-&gt;<b>addresses</b>()</dt> 
<dd>Returns a list of all server contact addresses (URIs)</dd> 
<dt>$obj-&gt;<b>charset</b>()</dt> 
<dd>Returns the charset to be used when sending,</dd>
</dl> <h3>Handlers</h3>
<dl> 
<dt>$obj-&gt;<b>compileClient</b>(%options)</dt> 
<dd>Compile a client handler. Returned is a subroutine which is called with a text represenation of the XML request, or an XML::LibXML tree. In SCALAR context, an XML::LibXML parsed tree of the answer message is returned. In LIST context, that answer is followed by a HASH which contains trace information.  <pre> -Option    --Default
  hook        &lt;undef&gt;
  kind        'request-response'
  xml_format  0
    </pre> </dd>
</dl> <dl> 
<dt>hook =&gt; CODE</dt> 
<dd>See section &quot;Use of the transport hook&quot;. When defined, the hook will be called, in stead of transmitting the message. The hook will gets three parameters passed in: the textual representation of the XML message to be transmitted, the trace HASH with all values collected so far, and the transporter object. The trace HASH will have a massive amount of additional information added as well. <p>You may add information to the trace. You have to return a textual representation of the XML answer, or &quot;undef&quot; to indicate that the message was totally unacceptable.</p> </dd> 
<dt>kind =&gt; STRING</dt> 
<dd>Kind of communication, as defined by WSDL.</dd> 
<dt>xml_format =&gt; 0|1|2</dt> 
<dd>[2.26] See XML::LibXML::Document subroutine toString. With '1', you will get beautified output.</dd>
</dl>  <h2>DETAILS</h2> <h3>Use of the transport hook</h3>
<p>A <i>transport hook</i> can be used to follow the process of creating a message to its furthest extend: it will be called with the data as used by the actual protocol, but will not connect to the internet. Within the transport hook routine, you have to simulate the remote server's activities.</p>
<p>There are two reasons to use a hook:</p>
<dl> 
<dt>.</dt> 
<dd>You want to fake a server, to produce a test environment.</dd> 
<dt>.</dt> 
<dd>You may need to modify the request or answer messages outside the reach of XML::Compile::SOAP, because something is wrong in either your WSDL of XML::Compile message processing.</dd>
</dl>
<p><i>XML and Header Modifications</i></p>
<p>Some servers require special extensions, which do not follow any standard (or logic). But even those features can be tricked, although it requires quite some programming skills.</p>
<p>The &quot;transport_hook&quot; routine is called with a $trace hash, one of whose entries is the UserAgent which was set up for the data transfer. You can modify the outgoing message XML body and headers, carry out the data exchange using the UserAgent, and then examine the returned Response for content and headers using methods similar to the following:</p>

<pre> sub transport_hook($$$)
 {   my ($request, $trace, $transporter) = @_;
     my $content = $request-&gt;content;
     # ... modify content if you need
     my $new_content = encode &quot;UTF-8&quot;, $anything;
     $request-&gt;content($new_content);
     $request-&gt;header(Content_Length =&gt; length $new_content);
     $request-&gt;header(Content_Type =&gt; 'text/plain; charset=UTF-8');
     # ... update the headers
     $request-&gt;header(Name =&gt; &quot;value&quot;);
     # sent the request myself
     my $ua = $trace-&gt;{user_agent};
     my $response = $ua-&gt;request($request);
     # ... check the response headers
     my $name = $response-&gt;header('Name');
     # ... use the response content
     my $received = $response-&gt;decoded_content || $response-&gt;content;
     $response;
 }
</pre>
<p>You should be aware that if you change the size or length of the content you MUST update the &quot;Content-Length&quot; header value, as demonstrated above.</p>
<p><i>Transport hook for debugging</i></p>
<p>The transport hook is a perfect means for producing automated tests. Also, the XML::Compile::SOAP module tests use it extensively. It works like this (for the SOAPHTTP simluation):</p>

<pre> use Test::More;
 sub fake_server($$)
 {  my ($request, $trace) = @_;
    my $content = $request-&gt;decoded_content;
    is($content, &lt;&lt;__EXPECTED_CONTENT);
&lt;SOAP-ENV:Envelope&gt;...&lt;/SOAP-ENV:Envelope&gt;
__EXPECTED_CONTENT
    HTTP::Response-&gt;new(200, 'Constant'
      , [ 'Content-Type' =&gt; 'text/xml' ]
      , &lt;&lt;__ANSWER
&lt;SOAP-ENV:Envelope&gt;...&lt;/SOAP-ENV:Envelope&gt;
__ANSWER
 }
</pre>
<p>Then, the fake server is initiated in one of the follow ways:</p>

<pre>  my $transport = XML::Compile::Transport::SOAPHTTP-&gt;new(...);
  my $http = $transport-&gt;compileClient(hook =&gt; \&amp;fake_server, ...);
  $wsdl-&gt;compileClient('GetLastTracePrice', transporter =&gt; $http);
</pre>
<p>or</p>

<pre>  my $soap = XML::Compile::SOAP11::Client-&gt;new(...);
  my $call = $soap-&gt;compileClient(encode =&gt; ..., decode =&gt; ...,
      transport_hook =&gt; \&amp;fake_server);
</pre>
<p>or</p>

<pre>  my $wsdl = XML::Compile::WSDL11-&gt;new(...);
  $wsdl-&gt;compileClient('GetLastTracePrice',
      transport_hook =&gt; \&amp;fake_server);
</pre>
<p><i>Transport hook for basic authentication</i></p>
<p>[Adapted from an example contributed by Kieron Johnson] This example shows a transport_hook for <b>compileClient()</b> to add to http headers for the basic http authentication. The parameter can also be used for <b>compileAll()</b> and many other related functions.</p>

<pre>  my $call = $wsdl-&gt;compileClient($operation
     , transport_hook =&gt; \&amp;basic_auth );
  # HTTP basic authentication encodes the username and password with
  # Base64. The encoded source string has format: &quot;username:password&quot;
  # With the below HTTP header being required:
  #        &quot;Authorization: Basic [encoded password]&quot;
  use MIME::Base64 'encode_base64';
  my $user     = 'myuserid' ;
  my $password = 'mypassword';
  sub basic_auth($$)
  {   my ($request, $trace) = @_;
      # Encode userid and password
      my $authorization = 'Basic '. encode_base64 &quot;$user:$password&quot;;
      # Modify http header to include basic authorisation
      $request-&gt;header(Authorization =&gt; $authorization );
      my $ua = $trace-&gt;{user_agent};
      $ua-&gt;request($request);
  }
</pre> <h2>Helpers</h2>
<dl> 
<dt>XML::Compile::Transport-&gt;<b>register</b>($uri)</dt> 
<dd>Declare an transporter type.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile-SOAP distribution version 3.28, built on August 01, 2022. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2007-2022 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
