---
title: "HTTP::Server::Simple(3)"
name: "http-server-simple"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-server-simple/"
description: "HTTP::Server::Simple – Lightweight HTTP server"
---

<p>HTTP::Server::Simple – Lightweight HTTP server</p> <h2>SYNOPSIS</h2>
<pre><code> use warnings;
 use strict;
 
 use HTTP::Server::Simple;
 
 my $server = HTTP::Server::Simple-&gt;new();
 $server-&gt;run();
However, normally you will sub-class the HTTP::Server::Simple::CGI module (see HTTP::Server::Simple::CGI);
 package Your::Web::Server;
 use base qw(HTTP::Server::Simple::CGI);
 
 sub handle_request {
     my ($self, $cgi) = @_;
     #... do something, print output to default
     # selected filehandle...
 }
 
 1;</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple standalone HTTP server. By default, it doesn't thread or fork. It does, however, act as a simple frontend which can be used to build a standalone web-based application or turn a CGI into one.</p>
<p>It is possible to use Net::Server classes to create forking, pre-forking, and other types of more complicated servers; see &quot;net_server&quot;.</p>
<p>By default, the server traps a few signals:</p>
<dl> 
<dt>HUP</dt> 
<dd>When you &quot;kill -HUP&quot; the server, it lets the current request finish being processed, then uses the &quot;restart&quot; method to re-exec itself. Please note that in order to provide restart-on-SIGHUP, HTTP::Server::Simple sets a SIGHUP handler during initialisation. If your request handling code forks you need to make sure you reset this or unexpected things will happen if somebody sends a HUP to all running processes spawned by your app (e.g. by &quot;kill -HUP &lt;script&gt;&quot;)</dd> 
<dt>PIPE</dt> 
<dd>If the server detects a broken pipe while writing output to the client, it ignores the signal. Otherwise, a client closing the connection early could kill the server.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> #!/usr/bin/perl
 {
 package MyWebServer;
 
 use HTTP::Server::Simple::CGI;
 use base qw(HTTP::Server::Simple::CGI);
 
 my %dispatch = (
     '/hello' =&gt; \&amp;resp_hello,
     # ...
 );
 
 sub handle_request {
     my $self = shift;
     my $cgi  = shift;
   
     my $path = $cgi-&gt;path_info();
     my $handler = $dispatch{$path};
 
     if (ref($handler) eq &quot;CODE&quot;) {
         print &quot;HTTP/1.0 200 OK\r\n&quot;;
         $handler-&gt;($cgi);
         
     } else {
         print &quot;HTTP/1.0 404 Not found\r\n&quot;;
         print $cgi-&gt;header,
               $cgi-&gt;start_html('Not found'),
               $cgi-&gt;h1('Not found'),
               $cgi-&gt;end_html;
     }
 }
 
 sub resp_hello {
     my $cgi  = shift;   # CGI.pm object
     return if !ref $cgi;
     
     my $who = $cgi-&gt;param('name');
     
     print $cgi-&gt;header,
           $cgi-&gt;start_html(&quot;Hello&quot;),
           $cgi-&gt;h1(&quot;Hello $who!&quot;),
           $cgi-&gt;end_html;
 }
 
 } 
 
 # start the server on port 8080
 my $pid = MyWebServer-&gt;new(8080)-&gt;background();
 print &quot;Use 'kill $pid' to stop server.\n&quot;;
</pre> <h2>METHODS</h2> <h3>HTTP::Server::Simple-&gt;new($port, $family)</h3>
<p>API call to start a new server. Does not actually start listening until you call &quot;-&gt;run()&quot;. If omitted, $port defaults to 8080, and $family defaults to Socket::AF_INET. The alternative domain is Socket::AF_INET6.</p> <h3>lookup_localhost</h3>
<p>Looks up the local host's IP address, and returns it. For most hosts, this is 127.0.0.1, or possibly &quot;::1&quot;.</p> <h3>port [NUMBER]</h3>
<p>Takes an optional port number for this server to listen on.</p>
<p>Returns this server's port. (Defaults to 8080)</p> <h3>family [NUMBER]</h3>
<p>Takes an optional address family for this server to use. Valid values are Socket::AF_INET and Socket::AF_INET6. All other values are silently changed into Socket::AF_INET for backwards compatibility with previous versions of the module.</p>
<p>Returns the address family of the present listening socket. (Defaults to Socket::AF_INET.)</p> <h3>host [address]</h3>
<p>Takes an optional host address for this server to bind to.</p>
<p>Returns this server's bound address (if any). Defaults to &quot;undef&quot; (bind to all interfaces).</p> <h3>background [ARGUMENTS]</h3>
<p>Runs the server in the background, and returns the process ID of the started process. Any arguments will be passed through to &quot;run&quot;.</p> <h3>run [ARGUMENTS]</h3>
<p>Run the server. If all goes well, this won't ever return, but it will start listening for &quot;HTTP&quot; requests. Any arguments passed to this will be passed on to the underlying Net::Server implementation, if one is used (see &quot;net_server&quot;).</p> <h3>net_server</h3>
<p>User-overridable method. If you set it to a Net::Server subclass, that subclass is used for the &quot;run&quot; method. Otherwise, a minimal implementation is used as default.</p> <h3>restart</h3>
<p>Restarts the server. Usually called by a HUP signal, not directly.</p> <h3>stdio_handle [FILEHANDLE]</h3>
<p>When called with an argument, sets the socket to the server to that arg.</p>
<p>Returns the socket to the server; you should only use this for actual socket-related calls like &quot;getsockname&quot;. If all you want is to read or write to the socket, you should use &quot;stdin_handle&quot; and &quot;stdout_handle&quot; to get the in and out filehandles explicitly.</p> <h3>stdin_handle</h3>
<p>Returns a filehandle used for input from the client. By default, returns whatever was set with &quot;stdio_handle&quot;, but a subclass could do something interesting here.</p> <h3>stdout_handle</h3>
<p>Returns a filehandle used for output to the client. By default, returns whatever was set with &quot;stdio_handle&quot;, but a subclass could do something interesting here.</p> <h2>IMPORTANT SUB-CLASS METHODS</h2>
<p>A selection of these methods should be provided by sub-classes of this module.</p> <h3>handler</h3>
<p>This method is called after setup, with no parameters. It should print a valid, <i>full</i> HTTP response to the default selected filehandle.</p> <h3>setup(name =&gt; $value, ...)</h3>
<p>This method is called with a name =&gt; value list of various things to do with the request. This list is given below.</p>
<p>The default setup handler simply tries to call methods with the names of keys of this list.</p>

<pre>  ITEM/METHOD   Set to                Example
  -----------  ------------------    ------------------------
  method       Request Method        &quot;GET&quot;, &quot;POST&quot;, &quot;HEAD&quot;
  protocol     HTTP version          &quot;HTTP/1.1&quot;
  request_uri  Complete Request URI  &quot;/foobar/baz?foo=bar&quot;
  path         Path part of URI      &quot;/foobar/baz&quot;
  query_string Query String          undef, &quot;foo=bar&quot;
  port         Received Port         80, 8080
  peername     Remote name           &quot;200.2.4.5&quot;, &quot;foo.com&quot;
  peeraddr     Remote address        &quot;200.2.4.5&quot;, &quot;::1&quot;
  peerport     Remote port           42424
  localname    Local interface       &quot;localhost&quot;, &quot;myhost.com&quot;
</pre> <h3>headers([Header =&gt; $value, ...])</h3>
<p>Receives HTTP headers and does something useful with them. This is called by the default &quot;setup()&quot; method.</p>
<p>You have lots of options when it comes to how you receive headers.</p>
<p>You can, if you really want, define &quot;parse_headers()&quot; and parse them raw yourself.</p>
<p>Secondly, you can intercept them very slightly cooked via the &quot;setup()&quot; method, above.</p>
<p>Thirdly, you can leave the &quot;setup()&quot; header as-is (or calling the superclass &quot;setup()&quot; for unknown request items). Then you can define &quot;headers()&quot; in your sub-class and receive them all at once.</p>
<p>Finally, you can define handlers to receive individual HTTP headers. This can be useful for very simple SOAP servers (to name a crack-fueled standard that defines its own special HTTP headers).</p>
<p>To do so, you'll want to define the &quot;header()&quot; method in your subclass. That method will be handed a (key,value) pair of the header name and the value.</p> <h3>accept_hook</h3>
<p>If defined by a sub-class, this method is called directly after an accept happens. An accept_hook to add SSL support might look like this:</p>

<pre>    sub accept_hook {
        my $self = shift;
        my $fh   = $self-&gt;stdio_handle;
        $self-&gt;SUPER::accept_hook(@_);
        my $newfh =
        IO::Socket::SSL-&gt;start_SSL( $fh, 
            SSL_server    =&gt; 1,
            SSL_use_cert  =&gt; 1,
            SSL_cert_file =&gt; 'myserver.crt',
            SSL_key_file  =&gt; 'myserver.key',
        )
        or warn &quot;problem setting up SSL socket: &quot; . IO::Socket::SSL::errstr();
        $self-&gt;stdio_handle($newfh) if $newfh;
    }
</pre> <h3>post_setup_hook</h3>
<p>If defined by a sub-class, this method is called after all setup has finished, before the handler method.</p> <h3>print_banner</h3>
<p>This routine prints a banner before the server request-handling loop starts.</p>
<p>Methods below this point are probably not terribly useful to define yourself in subclasses.</p> <h3>parse_request</h3>
<p>Parse the HTTP request line. Returns three values, the request method, request URI and the protocol.</p> <h3>parse_headers</h3>
<p>Parses incoming HTTP headers from STDIN, and returns an arrayref of &quot;(header =&gt; value)&quot; pairs. See &quot;headers&quot; for possibilities on how to inspect headers.</p> <h3>setup_listener</h3>
<p>This routine binds the server to a port and interface.</p> <h3>after_setup_listener</h3>
<p>This method is called immediately after setup_listener. It's here just for you to override.</p> <h3>bad_request</h3>
<p>This method should print a valid HTTP response that says that the request was invalid.</p> <h3>valid_http_method($method)</h3>
<p>Given a candidate HTTP method in $method, determine if it is valid. Override if, for example, you'd like to do some WebDAV. The default implementation only accepts &quot;GET&quot;, &quot;POST&quot;, &quot;HEAD&quot;, &quot;PUT&quot;, &quot;PATCH&quot;, &quot;DELETE&quot; and &quot;OPTIONS&quot;.</p> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Jesse Vincent, &lt;jesse@bestpractical.com&gt;. Original author.</p>
<p>Marcus Ramberg &lt;drave@thefeed.no&gt; contributed tests, cleanup, etc</p>
<p>Sam Vilain, &lt;samv@cpan.org&gt; contributed the CGI.pm split-out and header/setup API.</p>
<p>Example section by almut on perlmonks, suggested by Mark Fuller.</p> <h2>BUGS</h2>
<p>There certainly are some. Please report them via rt.cpan.org</p> <h2>LICENSE</h2>
<p>This software is Copyright (c) 2004-2015 Best Practical Solutions</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
