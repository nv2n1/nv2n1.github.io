---
title: "JSON::RPC::Legacy::Server::CGI(3)"
name: "json-rpc-legacy-server-cgi"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-legacy-server-cgi/"
description: "JSON::RPC::Legacy::Server::CGI – JSON-RPC sever for CGI"
---

<p>JSON::RPC::Legacy::Server::CGI – JSON-RPC sever for CGI</p> <h2>SYNOPSIS</h2>
<pre><code> # CGI version
 #--------------------------
 # In your CGI script
 use JSON::RPC::Legacy::Server::CGI;
 
 my $server = JSON::RPC::Legacy::Server::CGI-&gt;new;
 $server-&gt;dispatch('MyApp')-&gt;handle();
 
 # or  an array ref setting
 
 $server-&gt;dispatch( [qw/MyApp MyApp::Subclass/] )-&gt;handle();
 
 # or a hash ref setting
 
 $server-&gt;dispatch( {'/jsonrpc/API' =&gt; 'MyApp'} )-&gt;handle();
 
 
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
<p>Gets a client request.</p>
<p>Parses its JSON data.</p>
<p>Passes the server object and the object decoded from the JSON data to your procedure (method).</p>
<p>Takes your returned value (scalar or arrayref or hashref).</p>
<p>Sends a response.</p>
<p>Well, you write your procedure code only.</p> <h2>METHODS</h2>
<p>They are inherited from the JSON::RPC::Legacy::Server methods basically. The below methods are implemented in JSON::RPC::Legacy::Server::CGI.</p>
<dl> 
<dt>new</dt> 
<dd>Creates new JSON::RPC::Legacy::Server::CGI object.</dd> 
<dt>retrieve_json_from_post</dt> 
<dd>retrieves a JSON request from the body in POST method.</dd> 
<dt>retrieve_json_from_get</dt> 
<dd>In the protocol v1.1, 'GET' request method is also allowable. it retrieves a JSON request from the query string in GET method.</dd> 
<dt>response</dt> 
<dd>returns a response JSON data to a client.</dd> 
<dt>cgi</dt> 
<dd>returns the CGI object.</dd>
</dl> <h2>SEE ALSO</h2>
<p>JSON::RPC::Legacy::Server,</p>
<p>JSON::RPC::Legacy::Procedure,</p>
<p>JSON,</p>
<p>&lt;http://json-rpc.org/wd/JSON-RPC-1-1-WD-20060807.html&gt;,</p>
<p>&lt;http://json-rpc.org/wiki/specification&gt;,</p> <h2>AUTHOR</h2>
<p>Makamaka Hannyaharamitu, &lt;makamaka[at]cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2008 by Makamaka Hannyaharamitu</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
