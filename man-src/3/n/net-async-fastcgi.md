---
title: "Net::Async::FastCGI(3)"
name: "net-async-fastcgi"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-async-fastcgi/"
description: "\"Net::Async::FastCGI\" – use FastCGI with IO::Async"
---

<p>&quot;Net::Async::FastCGI&quot; – use FastCGI with IO::Async</p> <h2>SYNOPSIS</h2>
<p>As an adapter:</p><pre><code>   use Net::Async::FastCGI;
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new();
   my $fastcgi = Net::Async::FastCGI-&gt;new(
      on_request =&gt; sub {
         my ( $fastcgi, $req ) = @_;
         # Handle the request here
      }
   );
   $loop-&gt;add( $fastcgi );
   $fastcgi-&gt;listen(
      service =&gt; 1234,
      on_resolve_error =&gt; sub { die "Cannot resolve - $_[-1]\n" },
      on_listen_error  =&gt; sub { die "Cannot listen - $_[-1]\n" },
   );
   $loop-&gt;run;</code></pre><p>As a subclass:</p><pre><code>   package MyFastCGIResponder;
   use base qw( Net::Async::FastCGI );
   sub on_request
   {
      my $self = shift;
      my ( $req ) = @_;
      # Handle the request here
   }
   ...
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new();
   my $fastcgi;
   $loop-&gt;add( $fastcgi = MyFastCGIResponder-&gt;new( service =&gt; 1234 ) );
   $fastcgi-&gt;listen(
      service =&gt; 1234,
      on_resolve_error =&gt; sub { die "Cannot resolve - $_[-1]\n" },
      on_listen_error  =&gt; sub { die "Cannot listen - $_[-1]\n" },
   );
   $loop-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This module allows a program to respond asynchronously to FastCGI requests, as part of a program based on IO::Async. An object in this class represents a single FastCGI responder that the webserver is configured to communicate with. It can handle multiple outstanding requests at a time, responding to each as data is provided by the program. Individual outstanding requests that have been started but not yet finished, are represented by instances of Net::Async::FastCGI::Request.</p> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or CODE references in parameters:</p> <h3>on_request $req</h3>
<p>Invoked when a new FastCGI request is received. It will be passed a new Net::Async::FastCGI::Request object.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p>
<dl> 
<dt>on_request =&gt; CODE</dt> 
<dd>CODE references for &quot;on_request&quot; event handler.</dd> 
<dt>default_encoding =&gt; STRING</dt> 
<dd>Sets the default encoding used by all new requests. If not supplied then &quot;UTF-8&quot; will apply.</dd> 
<dt>stream_stdin =&gt; BOOL</dt> 
<dd>If true, requests will expect to handling streaming of stdin data. In this mode, the &quot;on_request&quot; event handler will be invoked once parameters for a new request have been received, even if the stdin stream is not yet complete.</dd>
</dl> <h2>METHODS</h2> <h3>listen</h3>
<pre>   $fcgi-&gt;listen( %args );
</pre>
<p>Start listening for connections on a socket, creating it first if necessary.</p>
<p>This method may be called in either of the following ways. To listen on an existing socket filehandle:</p>
<dl> 
<dt>handle =&gt; IO</dt> 
<dd>An IO handle referring to a listen-mode socket. This is now deprecated; use the &quot;handle&quot; key to the &quot;new&quot; or &quot;configure&quot; methods instead.</dd>
</dl>
<p>Or, to create the listening socket or sockets:</p>
<dl> 
<dt>service =&gt; STRING</dt> 
<dd>Port number or service name to listen on.</dd> 
<dt>host =&gt; STRING</dt> 
<dd>Optional. If supplied, the hostname will be resolved into a set of addresses, and one listening socket will be created for each address. If not, then all available addresses will be used.</dd>
</dl>
<p>This method may also require &quot;on_listen_error&quot; or &quot;on_resolve_error&quot; callbacks for error handling - see IO::Async::Listener for more detail.</p> <h2>Limits in FCGI_GET_VALUES</h2>
<p>The &quot;FCGI_GET_VALUES&quot; FastCGI request can enquire of the responder the maximum number of connections or requests it can support. Because this module puts no fundamental limit on these values, it will return some arbitrary numbers. These are given in package variables:</p>

<pre>   $Net::Async::FastCGI::MAX_CONNS = 1024;
   $Net::Async::FastCGI::MAX_REQS  = 1024;
</pre>
<p>These variables are provided in case the containing application wishes to make the library return different values in the request. These values are not actually used by the library, other than to fill in the values in response of &quot;FCGI_GET_VALUES&quot;.</p> <h2>Using a socket on STDIN</h2>
<p>When running a local FastCGI responder, the webserver will create a new INET socket connected to the script's STDIN file handle. To use the socket in this case, it should be passed as the &quot;handle&quot; argument.</p> <h2>SEE ALSO</h2>
<ul> <li>CGI::Fast - Fast CGI drop-in replacement of CGI; single-threaded, blocking mode.</li> <li>&lt;http://hoohoo.ncsa.uiuc.edu/cgi/interface.html&gt; - The Common Gateway Interface Specification</li> <li>&lt;http://www.fastcgi.com/devkit/doc/fcgi-spec.html&gt; - FastCGI Specification</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
