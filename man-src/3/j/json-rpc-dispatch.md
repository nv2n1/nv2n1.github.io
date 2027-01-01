---
title: "JSON::RPC::Dispatch(3)"
name: "json-rpc-dispatch"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-dispatch/"
description: "JSON::RPC::Dispatch – Dispatch JSON RPC Requests To Handlers"
---

<p>JSON::RPC::Dispatch – Dispatch JSON RPC Requests To Handlers</p> <h2>SYNOPSIS</h2>
<pre><code>    use JSON::RPC::Dispatch;
    my $router = Router::Simple-&gt;new; # or use Router::Simple::Declare
    $router-&gt;connect( method_name =&gt; {
        handler =&gt; $class_name_or_instance,
        action  =&gt; $method_name_to_invoke
    );
    my $dispatch = JSON::RPC::Dispatch-&gt;new(
        router =&gt; $router
    );
    sub psgi_app {
        $dispatch-&gt;handle_psgi( $env );
    }</code></pre><h2>DESCRIPTION</h2>
<p>See docs in JSON::RPC for details</p>
