---
title: "XMLRPC::Transport::HTTP(3)"
name: "xmlrpc-transport-http"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlrpc-transport-http/"
description: "XMLRPC::Transport::HTTP – Server/Client side HTTP support for XMLRPC::Lite"
---

<p>XMLRPC::Transport::HTTP – Server/Client side HTTP support for XMLRPC::Lite</p> <h2>SYNOPSIS</h2>
<dl> 
<dt>Client</dt> 
<dd> <pre>  use XMLRPC::Lite
    proxy =&gt; 'http://localhost/',
  # proxy =&gt; 'http://localhost/cgi-bin/xmlrpc.cgi', # local CGI server
  # proxy =&gt; 'http://localhost/',                   # local daemon server
  # proxy =&gt; 'http://login:password@localhost/cgi-bin/xmlrpc.cgi', # local CGI server with authentication
  ;
  print getStateName(1);
    </pre> </dd> 
<dt>CGI server</dt> 
<dd> <pre>  use XMLRPC::Transport::HTTP;
  my $server = XMLRPC::Transport::HTTP::CGI
    -&gt; dispatch_to('methodName')
    -&gt; handle
  ;
    </pre> </dd> 
<dt>Daemon server</dt> 
<dd> <pre>  use XMLRPC::Transport::HTTP;
  my $daemon = XMLRPC::Transport::HTTP::Daemon
    -&gt; new (LocalPort =&gt; 80)
    -&gt; dispatch_to('methodName')
  ;
  print &quot;Contact to XMLRPC server at &quot;, $daemon-&gt;url, &quot;\n&quot;;
  $daemon-&gt;handle;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This class encapsulates all HTTP related logic for a XMLRPC server, independent of what web server it's attached to. If you want to use this class you should follow simple guideline mentioned above.</p> <h3>PROXY SETTINGS</h3>
<p>You can use any proxy setting you use with LWP::UserAgent modules:</p>

<pre> XMLRPC::Lite-&gt;proxy('http://endpoint.server/',
                     proxy =&gt; ['http' =&gt; 'http://my.proxy.server']);
</pre>
<p>or</p>

<pre> $xmlrpc-&gt;transport-&gt;proxy('http' =&gt; 'http://my.proxy.server');
</pre>
<p>should specify proxy server for you. And if you use &quot;HTTP_proxy_user&quot; and &quot;HTTP_proxy_pass&quot; for proxy authorization SOAP::Lite should know how to handle it properly.</p> <h3>COOKIE-BASED AUTHENTICATION</h3>
<pre>  use HTTP::Cookies;
  my $cookies = HTTP::Cookies-&gt;new(ignore_discard =&gt; 1);
    # you may also add 'file' if you want to keep them between sessions
  my $xmlrpc = XMLRPC::Lite-&gt;proxy('http://localhost/');
  $xmlrpc-&gt;transport-&gt;cookie_jar($cookies);
</pre>
<p>Cookies will be taken from response and provided for request. You may always add another cookie (or extract what you need after response) with HTTP::Cookies interface.</p>
<p>You may also do it in one line:</p>

<pre>  $xmlrpc-&gt;proxy('http://localhost/',
                 cookie_jar =&gt; HTTP::Cookies-&gt;new(ignore_discard =&gt; 1));
</pre> <h3>COMPRESSION</h3>
<p>XMLRPC::Lite provides you option for enabling compression on wire (for HTTP transport only). Both server and client should support this capability, but this logic should be absolutely transparent for your application. Server will respond with encoded message only if client can accept it (client sends Accept-Encoding with 'deflate' or '*' values) and client has fallback logic, so if server doesn't understand specified encoding (Content-Encoding: deflate) and returns proper error code (415 NOT ACCEPTABLE) client will repeat the same request not encoded and will store this server in per-session cache, so all other requests will go there without encoding.</p>
<p>Having options on client and server side that let you specify threshold for compression you can safely enable this feature on both client and server side.</p>
<p>Compression will be enabled on client side IF: threshold is specified AND size of current message is bigger than threshold AND module Compress::Zlib is available. Client will send header 'Accept-Encoding' with value 'deflate' if threshold is specified AND module Compress::Zlib is available.</p>
<p>Server will accept compressed message if module Compress::Zlib is available, and will respond with compressed message ONLY IF: threshold is specified AND size of current message is bigger than threshold AND module Compress::Zlib is available AND header 'Accept-Encoding' is presented in request.</p> <h2>DEPENDENCIES</h2>
<pre> Crypt::SSLeay             for HTTPS/SSL
 HTTP::Daemon              for XMLRPC::Transport::HTTP::Daemon
 Apache, Apache::Constants for XMLRPC::Transport::HTTP::Apache
</pre> <h2>SEE ALSO</h2>
<pre> See ::CGI, ::Daemon and ::Apache for implementation details.
 See examples/XMLRPC/* for examples.
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2001 Paul Kulchenko. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Paul Kulchenko (paulclinger@yahoo.com)</p>
