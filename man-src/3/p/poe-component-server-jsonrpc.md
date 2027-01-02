---
title: "POE::Component::Server::JSONRPC(3)"
name: "poe-component-server-jsonrpc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-server-jsonrpc/"
description: "POE::Component::Server::JSONRPC – POE tcp or http based JSON-RPC server"
---

<p>POE::Component::Server::JSONRPC – POE tcp or http based JSON-RPC server</p> <h2>SYNOPSIS</h2>
<pre><code>    #http version:
    POE::Component::Server::JSONRPC::Http-&gt;new(
        # consider using something like JSON::MaybeXS for better performance
        json    =&gt; JSON::MaybeXS-&gt;new-&gt;utf8-&gt;allow_nonref,
        Port    =&gt; 3000,
        Handler =&gt; {
            'echo' =&gt; 'echo',
            'sum'  =&gt; 'sum',
        },
        SslKey  =&gt; '/path/to/the/server.key',
        SslCert =&gt; '/path/to/the/server.crt',
        Authenticate =&gt; \&amp;authentication_handler,
        # authentication_handler must be a function that takes two parameters login and password,
        # and returns true if connection is successful, false otherwise
    );
    #tcp version:
    POE::Component::Server::JSONRPC::Tcp-&gt;new(
        Port    =&gt; 3000,
        Handler =&gt; {
            'echo' =&gt; 'echo',
            'sum'  =&gt; 'sum',
        },
    );
    sub echo {
        my ($kernel, $jsonrpc, $id, @params) = @_[KERNEL, ARG0..$#_ ];
        $kernel-&gt;post( $jsonrpc =&gt; 'result' =&gt; $id, @params );
    }
    sub sum {
        my ($kernel, $jsonrpc, $id, @params) = @_[KERNEL, ARG0..$#_ ];
        $kernel-&gt;post( $jsonrpc =&gt; 'result' =&gt; $id, $params[0] + $params[1] );
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module is a POE component for tcp or http based JSON-RPC Server.</p>
<p>The specification is defined on http://json-rpc.org/ and this module use JSON-RPC 1.0 spec (1.1 does not cover tcp streams)</p> <h2>METHODS</h2> <h3>new</h3>
<p>Create JSONRPC component session and return the session id.</p>
<p>Parameters:</p>
<dl> 
<dt>Port</dt> 
<dd>Port number for listen.</dd> 
<dt>Handler</dt> 
<dd>Hash variable contains handler name as key, handler poe state name as value. <p>Handler name (key) is used as JSON-RPC method name.</p> <p>So if you send {&quot;method&quot;:&quot;echo&quot;}, this module call the poe state named &quot;echo&quot;.</p> </dd>
</dl> <h2>HANDLER PARAMETERS</h2>
<dl> 
<dt>ARG0</dt> 
<dd>A session id of PoCo::Server::JSONRPC itself.</dd> 
<dt>ARG1</dt> 
<dd>The id of the client you're treating, send that back in result/error.</dd> 
<dt>ARG2 .. ARGN</dt> 
<dd>JSONRPC argguments</dd>
</dl>
<p>ex) If you send following request</p>

<pre>    {&quot;method&quot;:&quot;echo&quot;, &quot;params&quot;:[&quot;foo&quot;, &quot;bar&quot;]}
</pre>
<p>then, &quot;echo&quot; handler is called and parameters is that ARG0 is component session id, ARG1 is client id, ARG2 &quot;foo&quot;, ARG3 &quot;bar&quot;.</p> <h2>HANDLER RESPONSE</h2>
<p>You must call either &quot;result&quot; or &quot;error&quot; state in your handlers to response result or error.</p>
<p>ex:</p>

<pre>   $kernel-&gt;post( $component_session_id =&gt; &quot;result&quot; =&gt; $client_id, &quot;result value&quot; )
</pre>
<p>$component_session_id is ARG0 in handler. If you do above, response is:</p>

<pre>   {&quot;result&quot;:&quot;result value&quot;, &quot;error&quot;:&quot;&quot;}
</pre> <h2>POE METHODS</h2>
<p>Inner method for POE states.</p> <h3>poe__start</h3> <h3>poe_init_server</h3>
<p>Should be defined in Http or Tcp</p> <h3>poe_input_handler</h3> <h3>poe_result</h3> <h3>poe_error</h3> <h3>poe_send</h3>
<p>Should be defined in Http or Tcp</p>
<p>Côme Chilliet &lt;mcmic@cpan.org&gt; Daisuke Murase &lt;typester@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
