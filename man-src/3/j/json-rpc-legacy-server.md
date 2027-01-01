---
title: "JSON::RPC::Legacy::Server(3)"
name: "json-rpc-legacy-server"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-legacy-server/"
description: "JSON::RPC::Server – Perl implementation of JSON-RPC sever"
---

<p>JSON::RPC::Server – Perl implementation of JSON-RPC sever</p> <h2>SYNOPSIS</h2>
<pre><code> # CGI version
 use JSON::RPC::Legacy::Server::CGI;
 
 my $server = JSON::RPC::Legacy::Server::CGI-&gt;new;
 $server-&gt;dispatch_to('MyApp')-&gt;handle();
 
 
 
 # Apache version
 # In apache conf
 
 PerlRequire /your/path/start.pl
 PerlModule MyApp
 
 &lt;Location /jsonrpc/API&gt;
      SetHandler perl-script
      PerlResponseHandler JSON::RPC::Legacy::Server::Apache
      PerlSetVar dispatch "MyApp"
      PerlSetVar return_die_message 0
 &lt;/Location&gt;
 
 
 
 # Daemon version
 use JSON::RPC::Legacy::Server::Daemon;
 
 JSON::RPC::Legacy::Server::Daemon-&gt;new(LocalPort =&gt; 8080);
                          -&gt;dispatch({'/jsonrpc/API' =&gt; 'MyApp'})
                          -&gt;handle();
 
 
 
 # FastCGI version
 use JSON::RPC::Legacy::Server::FastCGI;
 
 my $server = JSON::RPC::Legacy::Server::FastCGI-&gt;new;
 
    $server-&gt;dispatch_to('MyApp')-&gt;handle();</code></pre><h2>DESCRIPTION</h2>
<p>Gets a client request.</p>
<p>Parses its JSON data.</p>
<p>Passes the server object and the object decoded from the JSON data to your procedure (method).</p>
<p>Takes your returned value (scalar or arrayref or hashref).</p>
<p>Sends a response.</p>
<p>Well, you write your procedure code only.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Creates new JSON::RPC::Legacy::Server object.</dd> 
<dt>dispatch($package)</dt> 
 
<dt>dispatch([$package1, $package1, ...])</dt> 
 
<dt>dispatch({$path =&gt; $package, ...})</dt> 
<dd>Sets your procedure module using package name list or arrayref or hashref. Hashref version is used for path_info access.</dd> 
<dt>dispatch_to</dt> 
<dd>An alias to &quot;dispatch&quot;.</dd> 
<dt>handle</dt> 
<dd>Runs server object and returns a response.</dd> 
<dt>raise_error(%hash)</dt> 
<dd> <pre> return $server-&gt;raise_error(
    code =&gt; 501,
    message =&gt; &quot;This is error in my procedure.&quot;
 );
    </pre> <p>Sets an error. An error code number in your procedure is an integer between 501 and 899.</p> </dd> 
<dt>json</dt> 
<dd>Setter/Getter to json encoder/decoder object. The default value is JSON object in the below way:  <pre> JSON-&gt;new-&gt;utf8
    </pre> <p>In your procedure, changes its behaviour.</p>  <pre> $server-&gt;json-&gt;utf8(0);
    </pre> <p>The JSON coder creating method is &quot;create_json_coder&quot;.</p> </dd> 
<dt>version</dt> 
<dd>Setter/Getter to JSON-RPC protocol version used by a client. If version is 1.1, returns 1.1. Otherwise returns 0.</dd> 
<dt>charset</dt> 
<dd>Setter/Getter to charset. Default is 'UTF-8'.</dd> 
<dt>content_type</dt> 
<dd>Setter/Getter to content type. Default is 'application/json'.</dd> 
<dt>return_die_message</dt> 
<dd>When your program dies in your procedure, sends a return object with error message 'Procedure error' by default. <p>If this option is set, uses &quot;die&quot; message.</p>  <pre> sub your_procedure {
     my ($s) = @_;
    $s-&gt;return_die_message(1);
    die &quot;This is test.&quot;;
 }
    </pre> </dd> 
<dt>retrieve_json_from_post</dt> 
<dd>It is used by JSON::RPC::Legacy::Server subclass.</dd> 
<dt>retrieve_json_from_get</dt> 
<dd>In the protocol v1.1, 'GET' request method is also allowable. <p>It is used by JSON::RPC::Legacy::Server subclass.</p> </dd> 
<dt>response</dt> 
<dd>It is used by JSON::RPC::Legacy::Server subclass.</dd> 
<dt>request</dt> 
<dd>Returns HTTP::Request object.</dd> 
<dt>path_info</dt> 
<dd>Returns PATH_INFO.</dd> 
<dt>max_length</dt> 
<dd>Returns max content-length to your application.</dd> 
<dt>translate_error_message</dt> 
<dd>Implemented in your subclass. Three arguments (server object, error code and error message) are passed. It must return a message.  <pre> sub translate_error_message {
     my ($s, $code, $message) = @_;
     return $translation_jp_message{$code};
 }
    </pre> </dd> 
<dt>create_json_coder</dt> 
<dd>(Class method) Returns a JSON de/encoder in &quot;new&quot;. You can override it to use your favorite JSON de/encode.</dd>
</dl> <h2>RESERVED PROCEDURE</h2>
<p>When a client call a procedure (method) name 'system.foobar', JSON::RPC::Legacy::Server look up MyApp::system::foobar.</p>
<p>&lt;http://json-rpc.org/wd/JSON-RPC-1-1-WD-20060807.html#ProcedureCall&gt;</p>
<p>&lt;http://json-rpc.org/wd/JSON-RPC-1-1-WD-20060807.html#ServiceDescription&gt;</p>
<p>There is JSON::RPC::Legacy::Server::system::describe for default response of 'system.describe'.</p> <h2>SEE ALSO</h2>
<p>JSON</p>
<p>&lt;http://json-rpc.org/wd/JSON-RPC-1-1-WD-20060807.html&gt;</p>
<p>&lt;http://json-rpc.org/wiki/specification&gt;</p> <h2>AUTHOR</h2>
<p>Makamaka Hannyaharamitu, &lt;makamaka[at]cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2008 by Makamaka Hannyaharamitu</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
