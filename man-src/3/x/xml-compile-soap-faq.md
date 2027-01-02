---
title: "XML::Compile::SOAP::FAQ(3)"
name: "xml-compile-soap-faq"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-soap-faq/"
description: "XML::Compile::SOAP::FAQ – frequently asked questions"
---

<p>XML::Compile::SOAP::FAQ – frequently asked questions</p> <h2>DESCRIPTION</h2>
<p>On this page, a wild collection of questions are answered related to the XML::Compile::SOAP modules. Or better said: let's hope there will be more in the future. If you have contributions either in question or as answer, then please contribute via the xml mailinglist.</p>
<p>Also read XML::Compile::FAQ.</p> <h3>Modifing the messages</h3>
<p><i>add XML header fields</i></p>
<p>Although WSDLs offer a nice way to define header-fields explicitly, quite a number of applications require fields which are not described. Also some W3C standards play this game. See XML::Compile::SOAP::WSA for a complex example. A simple example follows here.</p>

<pre>  use warnings;
  use strict;
  package XML::Compile::SOAP::MYEXT;
  use base 'XML::Compile::SOAP::Extension';
  use Log::Report;
  use XML::Compile::SOAP::Util      qw/WSDL11/;
  use XML::Compile::Util            qw/pack_type/;
  my $my_ns = 'http://..../';
  my $my_schema_fie = 'aaa.xsd';
  sub wsdl11Init($@)
  {   my ($self, $wsdl, $args) = @_;
      $wsdl-&gt;addPrefixes(myprefix =&gt; $my_ns);
      $wsdl-&gt;importDefinitions($my_schema_file);
      $self;
  }
  sub soap11Operation$$)
  {   my ($self, $op, $args) = @_;
      # towards the server
      $op-&gt;addHeader(INPUT
        =&gt; &quot;myprefix_$fieldname&quot; =&gt; &quot;{$my_ns}$fieldtype&quot;);
      # in server answers
      $op-&gt;addHeader(OUTPUT =&gt; ...);
  }
</pre>
<p>With &quot;soap11ClientWrapper()&quot; and &quot;soap11HandlerWrapper()&quot; you can influence the client respectively server processing, for instance to fill-in default values.</p>
<p><i>adding HTTP headers</i></p>
<p>Some applications require to add headers to the HTTP headers sent or check headers which are received. SOAP is not about HTTP, so you have to dive deeper in the underlaying constructs; you have to construct the code references in more steps, not using the auto-generation mechanisms of some objects, by default hidden to you.</p>
<p>Examples of needs: authentication/cookies in the header, content (crypt) checksums, non-standard content-type headers.</p>
<p>The ::WSDL11 module detects that the soap-http protocol is needed. (There is also a pure http protocol defined in the SOAP spec, which is never used). When the operation gets compiled (with compileClient), the ::SOAPHTTP module is used to create the soap-http specific message transport logic. Then, that module uses LWP to do the actual HTTP exchange. To be able to access the in- and outgoing messages, you have to reach to that LWP::UserAgent.</p>
<p>Michael Ludwig contributed the following example (slightly adapted) Of course, select your own preferences carefully.</p>

<pre>  my $ua = LWP::UserAgent-&gt;new(timeout =&gt; 10);
  # First the HTTP logic
  # defaults when https is used
  $ua-&gt;ssl_opts(verify_hostname =&gt; 0, keep_alive =&gt; 1);
  # Auto-use cookies
  $ua-&gt;cookie_jar( {file =&gt; $my_jar_file
    , autosave =&gt; 1, ignore_discard =&gt; 1 });
  # Now, we need the SOAP logic
  my $trans = XML::Compile::Transport::SOAPHTTP
    -&gt;new(user_agent =&gt; $ua, address =&gt; $srv_url);
  # Finally the message, with explicit transporter
  my $call = $wsdl-&gt;compileClient($opname, transport =&gt; $trans);
  # Or more operations at the same time
  # $wsdl-&gt;compileCalls(transport =&gt; $trans);
  # $answer is the decoded XML content.
  my($answer, $trace) = $call-&gt;( \%parms );
  # If you need headers from the response HTTP headers.
  my $http_response = $trace-&gt;response;
  print $http_response-&gt;header('X-Secret');
</pre>
<p>You may know the $srv_url to get the address of the server, but you can also ask the operation itself. Here a different implementation:</p>

<pre>  my $op    = $wsdl-&gt;operation($opname);
  my $srv   = ($op-&gt;addresses)[0];
  my $trans = XML::Compile::Transport::SOAPHTTP-&gt;new(address =&gt; $srv
    , timeout =&gt; 15, ssl_opts =&gt; { verify_hostname =&gt; 0 });
  # Now configure the userAgent
  my $ua    = $trans-&gt;userAgent;
  ...
  my $call  = $op-&gt;compileClient(transport =&gt; $trans);
  ...
</pre>
<p>The LWP::UserAgent has many useful hooks (&lt;i&gt;Handlers&lt;/i&gt;), for instance &quot;request_send&quot; and &quot;response_done&quot;.</p>
<p>Even shorter, The next works as well. In the whole XML::Compile::SOAP suite, parameters passed on higher levels are passed to all lower levels. Yeh, unclean programming but useful.</p>

<pre>  my $ua    = $trans-&gt;userAgent;
  my $call  = $wsdl-&gt;compileClient(transport =&gt; $trans
    , user_agent =&gt; $ua);
</pre>
<p>When you only need to add simple authentication to the headers, you may use the magic of LWP: provide your server address into</p>

<pre>  http://user:password@example.com/service
</pre>
<p><i>add Basic Auth HTTP header</i></p>
<p>An simple example for the previous section, is the often needed basic authentication. You need something like this:</p>

<pre>   my $ua = LWP::UserAgent-&gt;new(timeout =&gt; 10);
   my $call = $wsdl-&gt;compileClient($operation, user_agent =&gt; $ua
    , transport_hook =&gt; \&amp;basic_auth);
   sub basic_auth($$)
   {   my ($request, $trace) = @_;
       $request-&gt;authorization_basic($user, $password);
       $ua-&gt;request($request);     # returns $response
   }
</pre>
<p>That's all. When you use XML::Compile::Cache to maintain the calls (advised), it would look like this:</p>

<pre>   $wsdl-&gt;compileCalls(user_agent =&gt; $ua, transport_hook =&gt; \&amp;basic_auth);
</pre> <h3>Collection XSD imports</h3>
<p>From a maintenance point of view, it is a very bad idea that some XML client implementations load all the required schemas on the moment they start off. The server may change the schemas at any moment, which may break the application at any moment. Also, network problems will cause the application to break easily. Therefore, XML::Compile requires the schemas to be on local disk (although you can use tricks with wget at start-up time to voluntarily give-up your stability)</p>
<p>To collect the imported schema files, you may use this (on the UNIX/Linux prompt)</p>

<pre>  wget -c -nv $(cat * |
                sed -n 's/.*schemaLocation=&quot;\([^&quot;]*\)&quot;.*/\1/p' |
                sort -u)
</pre>
<p>In your program, you typically start with</p>

<pre>  my $wsdl = XML::Compile::WSDL11-&gt;new($wsdl_filename);
  $wsdl-&gt;importDefinitions([glob &quot;*.xsd&quot;]);
</pre> <h3>Using SSL / https end-points</h3>
<p>Abeltje contributed an SSL usage example, which then got adapted to this:</p>

<pre>   use LWP::UserAgent;
   my $wsdl = XML::Compile::WSDL11-&gt;new($wsdlfn);
   # LWP 6.00 introduces ssl_opts
   @ENV{keys %lwp5_ssl} = values %lwp5_ssl
       if LWP::UserAgent-&gt;VERSION &lt; 6;
   my $ua = LWP::UserAgent-&gt;new(ssl_opts =&gt; \%lwp6_ssl);
   $wsdl-&gt;compileCalls(user_agent =&gt; $ua);
</pre>
<p>Do not forget to explicitly install &quot;LWP::Protocol::https&quot; !!!</p> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile-SOAP distribution version 3.28, built on August 01, 2022. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2007-2022 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
