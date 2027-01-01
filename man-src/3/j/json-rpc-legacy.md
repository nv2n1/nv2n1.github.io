---
title: "JSON::RPC::Legacy(3)"
name: "json-rpc-legacy"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-legacy/"
description: "JSON::RPC – Perl implementation of JSON-RPC 1.1 protocol"
---

<p>JSON::RPC – Perl implementation of JSON-RPC 1.1 protocol</p> <h2>DESCRIPTION</h2>
<pre> JSON-RPC is a stateless and light-weight remote procedure call (RPC)
 protocol for inter-networking applications over HTTP. It uses JSON
 as the data format for of all facets of a remote procedure call,
 including all application data carried in parameters.
</pre>
<p>quoted from &lt;http://json-rpc.org/wd/JSON-RPC-1-1-WD-20060807.html&gt;.</p>
<p>This module was in JSON package on CPAN before. Now its interfaces was completely changed.</p>
<p>The old modules - JSONRPC::Transport::HTTP and Apache::JSONRPC are deprecated. Please try to use JSON::RPC::Server and JSON::RPC::Client which support both JSON-RPC protocol version 1.1 and 1.0.</p> <h2>EXAMPLES</h2>
<p>CGI version.</p>

<pre> #--------------------------
 # In your application class
 package MyApp;
 
 use base qw(JSON::RPC::Procedure); # Perl 5.6 or more than
 
 sub echo : Public {    # new version style. called by clients
     # first argument is JSON::RPC::Server object.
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
 }
 
 
 #--------------------------
 # In your triger script.
 use JSON::RPC::Server::CGI;
 use MyApp;
 
 # simple
  JSON::RPC::Server::CGI-&gt;dispatch('MyApp')-&gt;handle();
 
 # or 
 JSON::RPC::Server::CGI-&gt;dispatch([qw/MyApp FooBar/])-&gt;handle();
 
 # or INFO_PATH version
 JSON::RPC::Server::CGI-&gt;dispatch({'/Test' =&gt; 'MyApp'})-&gt;handle();
 
 #--------------------------
 # Client
 use JSON::RPC::Client;
 
 my $client = new JSON::RPC::Client;
 my $uri = 'http://www.example.com/jsonrpc/Test';
 my $obj = {
    method  =&gt; 'sum', # or 'MyApp.sum'
    params  =&gt; [10, 20],
 };
 
 my $res = $client-&gt;call( $uri, $obj )
 
 if($res){
    if ($res-&gt;is_error) {
        print &quot;Error : &quot;, $res-&gt;error_message;
    }
    else {
        print $res-&gt;result;
    }
 }
 else {
    print $client-&gt;status_line;
 }
 
 # or
 
 $client-&gt;prepare($uri, ['sum', 'echo']);
 print $client-&gt;sum(10, 23);
</pre>
<p>See to JSON::RPC::Server::CGI, JSON::RPC::Server::Daemon, JSON::RPC::Server::Apache JSON::RPC::Client and JSON::RPC::Procedure.</p> <h2>ABOUT NEW VERSION</h2>
<dl> 
<dt>supports JSON-RPC protocol v1.1</dt> 

</dl> <h2>TODO</h2>
<dl> 
<dt>Document</dt> 
 
<dt>Examples</dt> 
 
<dt>More Tests</dt> 

</dl> <h2>AUTHOR</h2>
<p>Makamaka Hannyaharamitu, &lt;makamaka[at]cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2008 by Makamaka Hannyaharamitu</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
