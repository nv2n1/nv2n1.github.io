---
title: "JSON::RPC::Parser(3)"
name: "json-rpc-parser"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-parser/"
description: "JSON::RPC::Parser – Parse JSON RPC Requests from Plack::Request"
---

<p>JSON::RPC::Parser – Parse JSON RPC Requests from Plack::Request</p> <h2>SYNOPSIS</h2>
<pre><code>    use JSON::RPC::Parser;
    my $parser = JSON::RPC::Parser-&gt;new(
        coder =&gt; JSON-&gt;new
    );
    my $procedure = $parser-&gt;construct_from_req( $request );</code></pre><h2>DESCRIPTION</h2>
<p>Constructs a JSON::RPC::Procedure object from a Plack::Request object</p>
