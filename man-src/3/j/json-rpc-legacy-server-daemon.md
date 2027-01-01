---
title: "JSON::RPC::Legacy::Server::Daemon(3)"
name: "json-rpc-legacy-server-daemon"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-legacy-server-daemon/"
description: "JSON::RPC::Legacy::Server::Daemon – JSON-RPC sever for daemon"
---

<p>JSON::RPC::Legacy::Server::Daemon – JSON-RPC sever for daemon</p> <h2>SYNOPSIS</h2>
<pre><code> # Daemon version
 #--------------------------
 # In your daemon server script
 use JSON::RPC::Legacy::Server::Daemon;
 
 JSON::RPC::Legacy::Server::Daemon-&gt;new(LocalPort =&gt; 8080);
                          -&gt;dispatch({'/jsonrpc/API' =&gt; 'MyApp'})
                          -&gt;handle();
 
 #--------------------------
 # In your application class
 package MyApp;
 
 use base qw(JSON::RPC::Legacy::Procedure); # Perl 5.6 or more than
 
 sub echo : Public {    # new version style. called by clients
     # first argument is JSON::RPC::Legacy::Server object.
     return $_[1];
 }
 
 sub sum : Public(a:num, b:num) { # sets value into object member a, b.
     my ($s, $obj) = @_;
     # return a scalar value or a hashref or an arryaref.
     return $obj-&gt;{a} + $obj-&gt;{b};
 }
 
 sub a_private_method : Private {
     # ... can't be called by client
 }
 
 sub sum_old_style {  # old version style. taken as Public
     my ($s, @arg) = @_;
    return $arg[0] + $arg[1];
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module is for http daemon servers using HTTP::Daemon or HTTP::Daemon::SSL.</p> <h2>METHODS</h2>
<p>They are inherited from the JSON::RPC::Legacy::Server methods basically. The below methods are implemented in JSON::RPC::Legacy::Server::Daemon.</p>
<dl> 
<dt>new</dt> 
<dd>Creates new JSON::RPC::Legacy::Server::Daemon object. Arguments are passed to HTTP::Daemon or HTTP::Daemon::SSL.</dd> 
<dt>handle</dt> 
<dd>Runs server object and returns a response.</dd> 
<dt>retrieve_json_from_post</dt> 
<dd>retrieves a JSON request from the body in POST method.</dd> 
<dt>retrieve_json_from_get</dt> 
<dd>In the protocol v1.1, 'GET' request method is also allowable. it retrieves a JSON request from the query string in GET method.</dd> 
<dt>response</dt> 
<dd>returns a response JSON data to a client.</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTTP::Daemon,</p>
<p>HTTP::Daemon::SSL,</p>
<p>JSON::RPC::Legacy::Server,</p>
<p>JSON::RPC::Legacy::Procedure,</p>
<p>JSON,</p>
<p>&lt;http://json-rpc.org/wd/JSON-RPC-1-1-WD-20060807.html&gt;,</p>
<p>&lt;http://json-rpc.org/wiki/specification&gt;,</p> <h2>AUTHOR</h2>
<p>Makamaka Hannyaharamitu, &lt;makamaka[at]cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2008 by Makamaka Hannyaharamitu</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
